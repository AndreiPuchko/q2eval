import builtins


class Q2Eval:
    """
    Safe evaluator for simple Python expressions with a restricted set of built-in functions.

    Args:
        code_string (str|None): The code string to evaluate (optional).
        data_dict (dict): Variables and user-defined functions available in the evaluation context.
        white_list (list): List of allowed built-in function names (strings only).
        remove_builtins (bool): If True, removes built-in names from data_dict.
    """

    def __init__(
        self,
        code_string: None | str = None,
        data_dict: dict = {},
        white_list: list = [],
        remove_builtins=True,
    ):
        """
        Initialize Q2Eval.

        Args:
            code_string (str|None): The code string to evaluate (optional).
            data_dict (dict): Variables and user-defined functions available in the evaluation context.
            white_list (list): List of allowed built-in function names (strings only).
            remove_builtins (bool): If True, removes built-in names from data_dict.
        """
        self.compiled_code = None
        self.data_dict = {}
        self.WHITE_LIST = ["abs", "min", "max", "len", "round"]
        self._remove_builtins = remove_builtins
        self._set_code_string(code_string)
        self._set_data_dict(data_dict)
        # NOTE: Only add names of allowed built-in functions to white_list.
        # User-defined functions should be added to data_dict, not to white_list.
        for x in white_list:
            if isinstance(x, str) and x not in self.WHITE_LIST:
                self.WHITE_LIST.append(x)

    def _set_code_string(self, code_string: None | str):
        """
        Set and compile the code string for evaluation.

        Args:
            code_string (str|None): The code string to evaluate.
        """
        if code_string:
            self.code_string = code_string
            self.compiled_code = compile(self.code_string, "", "eval")
        elif code_string == "":
            self.code_string = ""
            self.compiled_code = None

    def _set_data_dict(self, data_dict: dict = {}):
        """
        Update the data dictionary for evaluation and enforce built-in restrictions.

        Args:
            data_dict (dict): Variables and user-defined functions available in the evaluation context.
        """
        if data_dict:
            self.data_dict.update(data_dict)
            if self._remove_builtins:
                for key in [x for x in self.data_dict.keys()]:
                    if key in dir(builtins):
                        del self.data_dict[key]
        if self.compiled_code:
            for x in self.compiled_code.co_names:
                if (x in ["exec", "eval", "compile", "__import__"]) or (
                    x.startswith("__")
                    or x.startswith("__")
                    or (x not in self.WHITE_LIST and x not in data_dict and x in dir(builtins))
                ):
                    raise Exception("Whilelist rule is broken")

    def eval(self, code_string: None | str = None, data_dict: dict = {}):
        """
        Evaluate the given code string with the provided data_dict.

        Args:
            code_string (str|None): The code string to evaluate (optional).
            data_dict (dict): Variables and user-defined functions available in the evaluation context.

        Returns:
            The result of the evaluated expression.

        Raises:
            Exception: If evaluation fails or a security rule is violated.
        """
        self._set_code_string(code_string)
        self._set_data_dict(data_dict)
        if self.compiled_code is None:
            return None
        # --- THE BULLETPROOF FIX: Force a Restricted Built-in Scope ---
        # 1. Create a dictionary containing ONLY the functions in your WHITE_LIST.
        safe_builtins = {name: getattr(builtins, name) for name in self.WHITE_LIST}
        # 2. Inject this restricted dictionary under the __builtins__ key.
        # This replaces the entire standard library with only your allowed functions.
        self.data_dict["__builtins__"] = safe_builtins
        # -------------------------------------------------------------
        try:
            result = eval(self.compiled_code, self.data_dict)
            del self.data_dict["__builtins__"]
            return result
        except Exception as e:
            error_text = f"SafeEval error: {e}"
            raise Exception(error_text)
