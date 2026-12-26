# Deep Q-Learning Agent for Traffic Signal Control

> 🛠️ This repository is a modified version of the original implementation by [Andrea Vidali](https://github.com/AndreaVidali/Deep-QLearning-Agent-for-Traffic-Signal-Control).  
> This extension adds a target network, Double DQN, separate value and advantage streams, and queue-length features. The simulation tracks waiting time and queues at a four-way intersection.

## Project Overview

This project implements a Deep Q-Learning agent to optimize traffic signal control in a four-way intersection scenario. The simulation environment is built using the SUMO traffic simulator, and the learning model is developed in Python using TensorFlow and Keras.

### 🌟 Key Features

1. **Stability**: Implemented **Target Network** and **Double DQN** to stabilize training and prevent oscillations.
2. **Enhanced State Representation**: The agent observes **Queue Length** (number of halted cars) in addition to vehicle positions.
3. **Improved Reward Function**:
   - **Waiting Time Reduction**: Primary reward based on change in cumulative waiting time
   - **Throughput Bonus**: +50 reward for each car that completes their journey
   - **Switch cost**: each change after the initial phase costs 10 points. The cost enters replay when the next observation completes the switching action’s transition.

### Validation

Run `python -m unittest discover -s tests` from the repository root with NumPy installed. A mocked intersection checks that the first action is free, a change costs 10, and holding the same phase costs nothing. Existing training artifacts predate the replay fix. Retrain before comparing results.

---

## Quick Setup

```bash
# Clone this repository
git clone https://github.com/vik090/deep-Q-Learning-Agent-for-Traffic-signal-Control.git
cd deep-Q-Learning-Agent-for-Traffic-signal-Control

# Create and activate virtual environment
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Navigate to TLCS directory
cd TLCS

# Run training
python training_main.py

# Run testing (after training)
python testing_main.py
```

---

## Requirements

### SUMO Traffic Simulator

Install SUMO and ensure it's available in your PATH.

**Installation:**

- **Windows**: Download from [SUMO Downloads](https://www.eclipse.org/sumo/)
- **macOS**: `brew install sumo`
- **Linux**: Follow [SUMO installation guide](https://sumo.dlr.de/docs/Installing/index.html)

**Set SUMO_HOME environment variable:**

- Windows: `setx SUMO_HOME "C:\Program Files (x86)\Eclipse\Sumo"`
- macOS/Linux: Add to `.bashrc` or `.zshrc`: `export SUMO_HOME="/usr/share/sumo"`

### Python Dependencies

Install Python dependencies using:

```bash
pip install -r requirements.txt
```

Main dependencies:

- TensorFlow/Keras (Deep Learning)
- NumPy (Numerical Computing)
- Matplotlib (Visualization)
- TraCI (SUMO Python Interface)

---

## Project Structure

```text
deep-Q-Learning-Agent-for-Traffic-signal-Control/
├── TLCS/
│   ├── __init__.py                     # Package initialization
│   ├── generator.py                    # Traffic data generation
│   ├── memory.py                       # Experience replay buffer
│   ├── model.py                        # Neural network model (Dueling DQN)
│   ├── testing_main.py                 # Entry point for testing
│   ├── testing_settings.ini            # Configuration file for testing
│   ├── testing_simulation.py           # Testing simulation logic
│   ├── training_main.py                # Entry point for training
│   ├── training_settings.ini           # Configuration file for training
│   ├── training_simulation.py          # Training simulation logic
│   ├── utils.py                        # Helper utility functions
│   ├── visualization.py                # Plotting and result visualization
│   ├── intersection/
│   │   ├── environment.edg.xml         # SUMO edge definitions
│   │   ├── environment.net.xml         # SUMO network file
│   │   ├── environment.nod.xml         # SUMO node definitions
│   │   ├── environment.tll.xml         # Traffic light logic
│   │   └── sumo_config.sumocfg         # SUMO configuration
│   └── models/                         # Saved models (gitignored)
│       └── model_X/
│           ├── trained_model.h5        # Trained model weights
│           ├── model_structure.png     # Model architecture diagram
│           ├── plot_reward_data.txt    # Training reward data
│           ├── plot_delay_data.txt     # Delay metrics
│           ├── plot_queue_data.txt     # Queue length metrics
│           └── training_settings.ini   # Training configuration snapshot
├── requirements.txt                    # Project dependencies
├── README.md                           # Project documentation
├── LICENSE                             # MIT License
└── .gitignore                          # Git ignore rules
```

---

## How It Works

1. **Traffic Generation**: Vehicles are generated with Weibull distribution and routed through a simulated four-way intersection using SUMO.
2. **State Representation**: The agent observes vehicle positions (discretized into cells) and queue lengths at each incoming road.
3. **Action Space**: 4 actions representing different traffic light phases (North-South Green, North-South Left, East-West Green, East-West Left).
4. **Training**: A Dueling Double DQN model learns to select optimal light signals that minimize waiting times and maximize throughput.
5. **Testing**: The trained model is evaluated on new traffic scenarios to measure performance.

---

## Configuration

### Training Configuration (`training_settings.ini`)

- **Simulation Parameters**: Episodes, max steps, cars generated
- **Model Architecture**: Layers, width, learning rate
- **Memory**: Experience replay buffer size
- **Agent**: State/action dimensions, discount factor

### Testing Configuration (`testing_settings.ini`)

- **Model Selection**: Choose which trained model to test
- **Simulation Parameters**: Test episode configuration
- **Visualization**: GUI mode for visual inspection

---

## Results

After training, results are saved in `TLCS/models/model_X/`:

- `trained_model.h5` - Trained neural network
- `model_structure.png` - Network architecture visualization
- `plot_reward_data.txt` / `plot_reward.png` - Cumulative reward per episode
- `plot_delay_data.txt` / `plot_delay.png` - Total delay per episode
- `plot_queue_data.txt` / `plot_queue.png` - Average queue length per episode

---

## Author

- **P Vikramsimha Reddy** – *Adapted and maintained*
- Based on original work by **Andrea Vidali** – University of Milano-Bicocca

---

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## Contributing

Contributions are welcome! Here's how you can help:

### Reporting Issues

If you find a bug, please create an issue with:

- Clear title and description
- Steps to reproduce the problem
- Expected vs actual behavior
- Environment details (OS, Python version, SUMO version)

### Pull Requests

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Make your changes and test thoroughly
4. Commit with clear messages: `git commit -m "Add feature"`
5. Push to your fork: `git push origin feature/your-feature`
6. Submit a Pull Request

### Code Guidelines

- Follow PEP 8 style guide
- Add docstrings to functions and classes
- Keep functions modular and focused
- Test both training and testing modes
- Update documentation as needed

### Areas for Contribution

**High Priority:**

- Add unit tests for core modules
- Performance optimization
- Visualization dashboards
- Support for different intersection types

**Medium Priority:**

- Implement additional DQN variants (Rainbow DQN, etc.)
- Add RL baselines for comparison
- Logging and monitoring capabilities

**Low Priority:**

- Multi-intersection scenarios
- Web-based visualization
- Docker containerization

---

## Acknowledgments

- Original implementation by [Andrea Vidali](https://github.com/AndreaVidali/Deep-QLearning-Agent-for-Traffic-Signal-Control)
- SUMO Traffic Simulator by DLR
- TensorFlow and Keras teams
