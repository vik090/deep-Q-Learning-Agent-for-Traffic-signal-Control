import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'   # silence TF C++ warnings

import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers, losses
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.utils import plot_model
from tensorflow.keras.models import load_model

import numpy as np
import sys


class TrainModel:
    def __init__(self, num_layers, width, batch_size, learning_rate, input_dim, output_dim):
        self._input_dim = input_dim
        self._output_dim = output_dim
        self._batch_size = batch_size
        self._learning_rate = learning_rate
        self._model = self._build_model(num_layers, width)
        self._target_model = self._build_model(num_layers, width)  # Create target model
        self.update_target_model()  # Initialize target model weights

    def _build_model(self, num_layers, width):
        """
        Build and compile a fully connected DQN network
        """
        inputs = keras.Input(shape=(self._input_dim,))
        x = layers.Dense(width, activation='relu')(inputs)

        for _ in range(num_layers):
            x = layers.Dense(width, activation='relu')(x)

        # Dueling DQN: Split into Value and Advantage streams
        # Value stream: estimates the value of the state V(s)
        value_stream = layers.Dense(width, activation='relu')(x)
        value = layers.Dense(1, activation='linear')(value_stream)

        # Advantage stream: estimates the advantage of each action A(s,a)
        advantage_stream = layers.Dense(width, activation='relu')(x)
        advantage = layers.Dense(self._output_dim, activation='linear')(advantage_stream)

        # Combine streams: Q(s,a) = V(s) + (A(s,a) - mean(A(s,a)))
        # Wrap the calculation in a Lambda layer to handle KerasTensors correctly
        def dueling_dqn_output(args):
            v, a = args
            return v + (a - tf.reduce_mean(a, axis=1, keepdims=True))

        outputs = layers.Lambda(dueling_dqn_output, output_shape=(self._output_dim,))([value, advantage])

        model = keras.Model(inputs=inputs, outputs=outputs, name='traffic_dqn_model')

        # modern optimizer + mse loss
        model.compile(
            loss='mse',
            optimizer=Adam(learning_rate=self._learning_rate)
        )

        return model

    def update_target_model(self):
        """
        Copy weights from the main model to the target model
        """
        self._target_model.set_weights(self._model.get_weights())

    def predict_one(self, state):
        """
        Predict Q-values for a single state
        """
        state = np.expand_dims(state, axis=0)
        return self._model.predict(state, verbose=0)

    def predict_batch(self, states):
        """
        Predict Q-values for a batch of states
        """
        return self._model.predict(states, verbose=0)
    
    def predict_target_batch(self, states):
        """
        Predict Q-values for a batch of states using the target model
        """
        return self._target_model.predict(states, verbose=0)

    def train_batch(self, states, q_sa):
        """
        Train network using a batch of updated Q-values
        """
        self._model.fit(
            states,
            q_sa,
            epochs=1,
            verbose=0   # removes tensorflow training output
        )

    def save_model(self, path):
        """
        Save the trained model + architecture image
        """
        os.makedirs(path, exist_ok=True)

        self._model.save(os.path.join(path, 'trained_model.h5'))

        # Save model structure diagram (optional)
        try:
            plot_model(
                self._model,
                to_file=os.path.join(path, 'model_structure.png'),
                show_shapes=True,
                show_layer_names=True
            )
        except Exception as e:
            print(f"Warning: Could not save model structure diagram: {e}")

    @property
    def input_dim(self):
        return self._input_dim

    @property
    def output_dim(self):
        return self._output_dim

    @property
    def batch_size(self):
        return self._batch_size


class TestModel:
    def __init__(self, input_dim, model_path):
        self._input_dim = input_dim
        self._model = self._load_model_from_folder(model_path)

    def _load_model_from_folder(self, model_folder_path):
        """
        Load the model stored in the folder
        """
        model_file_path = os.path.join(model_folder_path, 'trained_model.h5')

        if os.path.isfile(model_file_path):
            # Define the custom function for loading
            def dueling_dqn_output(args):
                v, a = args
                return v + (a - tf.reduce_mean(a, axis=1, keepdims=True))
            
            # Load model with custom objects
            return load_model(model_file_path, custom_objects={'dueling_dqn_output': dueling_dqn_output}, compile=False)
        else:
            sys.exit("Error: Model file not found in: " + model_folder_path)

    def predict_one(self, state):
        """
        Predict Q-values for a single state
        """
        state = np.expand_dims(state, axis=0)
        return self._model.predict(state, verbose=0)

    @property
    def input_dim(self):
        return self._input_dim
