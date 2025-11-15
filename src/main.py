"""
Password Generator Module

Author: Sobhan Kohanpour  
Date: 11/15/2025

This module provides a flexible framework for generating different types of passwords:
- Random passwords with optional numbers and symbols
- Memorable passwords composed of real English words
- Numeric PINs of arbitrary length

It uses the `nltk` corpus for word-based password generation and supports customization
for each password type.
"""

import random
import string
from abc import ABC, abstractmethod

import nltk

# Ensure the word corpus is available for memorable password generation
nltk.download('words')


class PasswordGenerator(ABC):
    """Abstract base class for all password generators.
    Subclasses must implement the `generate` method.
    """

    @abstractmethod
    def generate(self) -> str:
        """Generate a password string.
        """
        pass


class RandomPasswordGenerator(PasswordGenerator):
    """Generates a random password using letters, and optionally numbers and symbols.
    """

    def __init__(
        self,
        length: int = 8,
        include_numbers: bool = False,
        include_symbols: bool = False
    ):
        
        """Initialize the random password generator.

        :length: Length of the password.
        :include_numbers: Whether to include digits.
        :include_symbols: Whether to include punctuation symbols.
        """
        self.length = length
        self.characters = string.ascii_letters
        if include_numbers:
            self.characters += string.digits
        if include_symbols:
            self.characters += string.punctuation

    def generate(self) -> str:
        """Generate a random password.
        """
        return "".join(random.choice(self.characters) for _ in range(self.length))


class MemorablePasswordGenerator(PasswordGenerator):
    """Generates a password composed of real English words for better memorability.
    """

    def __init__(
        self,
        number_of_words: int = 4,
        separator: str = '-',
        capitalization: bool = False,
        vocabulary: list[str] = None
    ):
        """Initialize the memorable password generator.

        :number_of_words: Number of words in the password.
        :separator: Separator between words.
        :capitalization: Whether to capitalize all words.
        :vocabulary: Custom vocabulary list. Defaults to nltk corpus.
        """
        if vocabulary is None:
            vocabulary = nltk.corpus.words.words()
        self.vocabulary = vocabulary
        self.number_of_words = number_of_words
        self.capitalization = capitalization
        self.separator = separator

    def generate(self) -> str:
        """enerate a memorable password.
        """
        password_words = [random.choice(self.vocabulary) for _ in range(self.number_of_words)]
        if self.capitalization:
            password_words = [word.upper() for word in password_words]
        return self.separator.join(password_words)


class PinGenerator(PasswordGenerator):
    """Generates a numeric PIN of specified length.
    """

    def __init__(self, length: int):
        """Initialize the PIN generator.
        :length: Number of digits in the PIN.
        """
        self.length = length

    def generate(self) -> str:
        """Generate a numeric PIN.
        """
        return "".join(random.choice(string.digits) for _ in range(self.length))

if __name__ == "__main__":
    print("🔐 Welcome to the Password Generator by Sobhan Kohanpour!")
    print("You can generate one of the following types of passwords:")
    print("1. Pin\n2. Random\n3. Memorable")

    while True:
        kind = input("\nEnter the type of password you want (Pin, Random, Memorable) or 'exit' to quit: ").strip().lower()

        if kind == 'exit':
            print("👋 Goodbye! Stay secure.")
            break

        if kind not in ['pin', 'random', 'memorable']:
            print("❌ Invalid input. Please choose from 'Pin', 'Random', or 'Memorable'.")
            continue

        try:
            if kind == 'pin':
                length = int(input("Enter desired PIN length (e.g., 4 or 6): "))
                if length <= 0:
                    raise ValueError("Length must be positive.")
                generator = PinGenerator(length)

            elif kind == 'random':
                length = int(input("Enter password length (e.g., 8, 12, 16): "))
                include_numbers = input("Include numbers? (y/n): ").strip().lower() == 'y'
                include_symbols = input("Include symbols? (y/n): ").strip().lower() == 'y'
                generator = RandomPasswordGenerator(length, include_numbers, include_symbols)

            elif kind == 'memorable':
                num_words = int(input("How many words should the password contain? (e.g., 4): "))
                separator = input("Choose a separator (e.g., '-', '_', ''): ")
                capitalize = input("Capitalize all words? (y/n): ").strip().lower() == 'y'
                generator = MemorablePasswordGenerator(num_words, separator, capitalize)

            password = generator.generate()
            print(f"\n✅ Your generated {kind.capitalize()} password is:\n👉 {password}")

        except Exception as e:
            print(f"⚠️ Error: {e}")