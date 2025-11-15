# 🔐 Password Generator

A flexible and extensible Python module for generating secure, customizable passwords—including random strings, memorable word-based phrases, and numeric PINs. Designed with clarity, modularity, and user experience in mind.

---

## 📦 Features

- **Random Passwords**  
  Generate secure passwords with letters, digits, and symbols.

- **Memorable Passwords**  
  Create easy-to-remember passwords using real English words from the NLTK corpus.

- **PIN Generator**  
  Produce numeric PINs of any length.

- **Interactive CLI**  
  Friendly command-line interface with input validation and customization prompts.

- **Extensible Architecture**  
  Built on an abstract base class for easy extension and testing.

---

## 🧠 Design Overview

This project follows an object-oriented design using Python's `abc` module to define a common interface for all password generators:

```python
class PasswordGenerator(ABC):
    @abstractmethod
    def generate(self) -> str:
        pass
```

Three concrete implementations:

| Class                     | Description                                      |
|--------------------------|--------------------------------------------------|
| `RandomPasswordGenerator`| Random characters with optional digits/symbols   |
| `MemorablePasswordGenerator` | Real words with optional capitalization and separators |
| `PinGenerator`           | Numeric PINs of specified length                 |

---

## 📁 Project Structure

```text
password-generator/
├── src/
│   ├── main.py         # Main script with CLI and generator logic
│   └── README.md       # Documentation file
```

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/sobhankohanpour/password-generator.git
cd password-generator
```

### 2. Install Dependencies

```bash
pip install nltk
```

The script will automatically download the required NLTK corpus (`words`).

---

## 🧪 Usage

Run the script interactively:

```bash
python src/main.py
```

You'll be prompted to choose:

- Password type: `Pin`, `Random`, or `Memorable`
- Customization options (length, symbols, separators, etc.)
- Option to generate multiple passwords or exit

---

## 🛠 Example Output

```text
🔐 Welcome to the Password Generator by Sobhan Kohanpour!
Enter the type of password you want (Pin, Random, Memorable) or 'exit' to quit: memorable
How many words should the password contain? (e.g., 4): 3
Choose a separator (e.g., '-', '_', ''): _
Capitalize all words? (y/n): y

✅ Your generated Memorable password is:
👉 APPLE_TREE_SUNSET
```

---

## 📚 Dependencies

- Python 3.7+
- `nltk` (Natural Language Toolkit)

---

## 🧩 Extending the Project

To add a new password type:

1. Subclass `PasswordGenerator`
2. Implement the `generate()` method
3. Add CLI logic under `if __name__ == "__main__"` block

---

## 👨‍💻 Author

**Sobhan Kohanpour**  
Date: November 15, 2025  
Modular design, academic clarity, and user-focused engineering.
