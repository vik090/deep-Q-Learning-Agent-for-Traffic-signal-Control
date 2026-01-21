"""Memory module for Experience Replay Buffer.

This module implements the experience replay memory buffer used in Deep Q-Learning.
It stores past experiences (state, action, reward, next_state) and provides random
sampling for training the neural network.
"""

import random

class Memory:
    """
    Experience Replay Memory Buffer for Deep Q-Learning.
    
    Stores experiences as tuples of (state, action, reward, next_state) and
    provides random sampling for breaking temporal correlations in training data.
    
    Args:
        size_max (int): Maximum number of experiences to store
        size_min (int): Minimum number of experiences before sampling is allowed
    """
    def __init__(self, size_max, size_min):
        self._samples = []
        self._size_max = size_max
        self._size_min = size_min


    def add_sample(self, sample):
        """
        Add a sample into the memory
        """
        self._samples.append(sample)
        if self._size_now() > self._size_max:
            self._samples.pop(0)  # if the length is greater than the size of memory, remove the oldest element


    def get_samples(self, n):
        """
        Get n samples randomly from the memory
        """
        if self._size_now() < self._size_min:
            return []

        if n > self._size_now():
            return random.sample(self._samples, self._size_now())  # get all the samples
        else:
            return random.sample(self._samples, n)  # get "batch size" number of samples


    def _size_now(self):
        """
        Check how full the memory is
        """
        return len(self._samples)