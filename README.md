# Python for Maths – Practicals

Python programs for my maths practicals.

| Exp | Topic | Libraries |
| --- | --- | --- |
| 1 | Set operations (union, intersection, difference, Cartesian product) | built-in only |
| 2 | Relation properties (reflexive, symmetric, transitive, equivalence) | built-in only |
| 3 | Injective, surjective and bijective functions | built-in only |
| 4 | Mean, median, mode | `statistics` (built-in) |
| 5 | Variance and standard deviation | `statistics` (built-in) |
| 6 | Probability with a deck of cards | `math`, `fractions` (built-in) |
| 7 | Gradient, divergence and curl | built-in only (SymPy version needs `sympy`) |

## Setup

### 1. Install Python (only on a computer that doesn't have it)

Download Python 3.9 or newer from <https://www.python.org/downloads/>.
On Windows, tick **"Add python.exe to PATH"** during installation.

Check it worked:

```bash
python --version
```
PS C:\Users\Aniket\Desktop\Python for maths> python --version
Python 3.14.7

### 2. Install the libraries

Open a terminal in this folder and run:

```bash
pip install -r requirements.txt
```

If `pip` isn't recognised, use:

```bash
python -m pip install -r requirements.txt
```

## Run

```bash
python "Exp1/maths exp1.py"
```

Change the folder and file name for other experiments. The quotes are needed because the file names contain spaces.

Exp 4 and Exp 5 ask for input. Type numbers separated by spaces, e.g. `2 3 6 8 9`.