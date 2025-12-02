# Q2Eval

Q2Eval is a Python library for safely evaluating simple Python expressions with strict security controls. It is designed to allow only a limited set of built-in functions and to block access to dangerous operations, making it suitable for use cases where user-provided code needs to be evaluated securely.

## Features

- Restricts evaluation to a whitelist of safe built-in functions (`abs`, `min`, `max`, `len`, `round` by default).
- Blocks access to dangerous built-ins like `exec`, `eval`, `compile`, and `__import__`.
- Prevents access to dunder methods and attributes.
- Allows custom extension of the whitelist.
- Optionally removes built-in names from the data dictionary.

## Installation

Copy the `q2eval` directory into your project or install via your preferred method.

## Usage

```python
from q2eval import Q2Eval

# Basic arithmetic
sfe = Q2Eval(data_dict={"a": 1, "b": 2})
print(sfe.eval("a + b"))  # Output: 3

# Using whitelisted built-ins
sfe = Q2Eval(data_dict={"nums": [1, 2, 3]})
print(sfe.eval("len(nums)"))  # Output: 3

# User-defined function (add to data_dict, not white_list)
def double(x):
    """Return double the input value."""
    return x * 2

sfe = Q2Eval(data_dict={"x": 5, "double": double})
print(sfe.eval("double(x)"))  # Output: 10
```

## API

### `Q2Eval`

```python
class Q2Eval:
    """
    Safe evaluator for simple Python expressions with a restricted set of built-in functions.

    Args:
        code_string (str|None): The code string to evaluate (optional).
        data_dict (dict): Variables and user-defined functions available in the evaluation context.
        white_list (list): List of allowed built-in function names (strings only).
        remove_builtins (bool): If True, removes built-in names from data_dict.

    Methods:
        eval(code_string=None, data_dict={}):
            Evaluate the given code string with the provided data_dict.
    """
    ...
```

#### Example

```python
def square(x):
    """Return the square of x."""
    return x * x

sfe = Q2Eval(data_dict={"x": 4, "square": square})
print(sfe.eval("square(x)"))  # Output: 16
```

## Security

Q2Eval is designed to block common Python sandbox escapes and restricts access to dangerous built-ins and dunder attributes. However, **never use this or any eval-based solution to execute untrusted code in a production environment without additional sandboxing**.

## Testing

Run all tests using `pytest`:

```bash
pytest
```

## License

MIT License