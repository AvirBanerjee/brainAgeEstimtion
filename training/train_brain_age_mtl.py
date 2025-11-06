import os
import pandas as pd
import tensorflow as tf
from tensorflow.keras import layers, models, optimizers, losses, metrics
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping, ReduceLROnPlateau
from tensorflow.config import threading

# ================================
# CPU Optimization
# ================================
threading.set_intra_op_parallelism_threads(4)  # adjust according to CPU cores
threading.set_inter_op_parallelism_threads(4)

# ================================
# Config
# ================================
IMG_SIZE = (128, 128)   # Smaller images for CPU
BATCH_SIZE = 8
EPOCHS = 30

CSV_PATH = "datasets/brain_age_metadata.csv"

# ================================
# Load Metadata
# ================================
df = pd.read_csv(CSV_PATH)
print("[INFO] Total samples:", len(df))

# Encode dementia labels
df["label"] = df["label"].astype("category")
df["label_idx"] = df["label"].cat.codes

num_classes = df["label_idx"].nunique()
print("[INFO] Classes:", df["label"].unique().tolist())

# Normalize age (scale 0-1)
df["age_scaled"] = df["age"] / df["age"].max()

# ================================
# TensorFlow Dataset Loader
# ================================
def decode_img(filepath, age_scaled, label_idx):
    img = tf.io.read_file(filepath)
    img = tf.image.decode_jpeg(img, channels=3)
    img = tf.image.resize(img, IMG_SIZE)
    img = img / 255.0
    return img, {"age_output": tf.cast(age_scaled, tf.float32),
                 "class_output": tf.one_hot(label_idx, num_classes)}

filepaths = df["filepath"].values
ages_scaled = df["age_scaled"].values
labels = df["label_idx"].values

dataset = tf.data.Dataset.from_tensor_slices((filepaths, ages_scaled, labels))
dataset = dataset.map(decode_img, num_parallel_calls=tf.data.AUTOTUNE)

# Shuffle and split dataset (80% train, 20% val)
train_size = int(0.8 * len(df))
dataset = dataset.shuffle(buffer_size=len(df))
train_ds = dataset.take(train_size).batch(BATCH_SIZE).prefetch(tf.data.AUTOTUNE)
val_ds = dataset.skip(train_size).batch(BATCH_SIZE).prefetch(tf.data.AUTOTUNE)

# ================================
# Multi-task Model (MobileNetV2)
# ================================
base_model = MobileNetV2(include_top=False, input_shape=(IMG_SIZE[0], IMG_SIZE[1], 3), weights=None)
base_model.trainable = True

x = layers.GlobalAveragePooling2D()(base_model.output)
x = layers.Dropout(0.3)(x)

# Age regression head
age_output = layers.Dense(1, name="age_output")(x)

# Dementia classification head
class_output = layers.Dense(num_classes, activation="softmax", name="class_output")(x)

model = models.Model(inputs=base_model.input, outputs=[age_output, class_output])

# ================================
# Compile Model with Loss Weights
# ================================
model.compile(
    optimizer=optimizers.Adam(1e-4),
    loss={
        "age_output": losses.MeanSquaredError(),
        "class_output": losses.CategoricalCrossentropy()
    },
    loss_weights={
        "age_output": 0.01,       # scale age loss down
        "class_output": 1.0
    },
    metrics={
        "age_output": [metrics.MeanAbsoluteError()],
        "class_output": [metrics.CategoricalAccuracy()]
    }
)

model.summary()

# ================================
# Callbacks
# ================================
checkpoint = ModelCheckpoint("models/multitask_brain_model.h5", save_best_only=True, monitor="val_loss")
earlystop = EarlyStopping(patience=5, restore_best_weights=True, monitor="val_loss")
reduce_lr = ReduceLROnPlateau(monitor='val_loss', factor=0.5, patience=3, min_lr=1e-6)

# ================================
# Training
# ================================
history = model.fit(
    train_ds,
    validation_data=val_ds,
    epochs=EPOCHS,
    callbacks=[checkpoint, earlystop, reduce_lr]
)

print("[INFO] Training complete. Model saved at models/multitask_brain_model.h5")
