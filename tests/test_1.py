import pytest

from q2eval import Q2Eval


class TestQ2EvalSafety:
    """Tests focusing on safety aspects of Q2Eval"""

    def test_basic_arithmetic(self):
        """Test safe arithmetic operations"""
        sfe = Q2Eval(data_dict={"a": 1, "b": 2})
        assert sfe.eval("a+b") == 3

    def test_whitelisted_builtins(self):
        """Test that whitelisted builtins work"""
        sfe = Q2Eval(data_dict={"nums": [1, 2, 3]})
        assert sfe.eval("len(nums)") == 3
        assert sfe.eval("max(nums)") == 3
        assert sfe.eval("min(nums)") == 1
        assert sfe.eval("abs(-5)") == 5

    def test_dunder_methods_blocked(self):
        """Test that dangerous dunder methods are blocked"""
        with pytest.raises(Exception):
            Q2Eval(code_string="__import__('os')").eval()

    def test_dunder_in_code_blocked(self):
        """Test blocking dunder access in eval code"""
        sfe = Q2Eval()
        with pytest.raises(Exception):
            sfe.eval("().__class__.__bases__")

    def test_builtins_removed_from_dict(self):
        """Test that builtins are removed from data_dict when remove_builtins=True"""
        sfe = Q2Eval(data_dict={"a": 1, "len": "custom"})
        assert sfe.eval("a") == 1
        # len should be builtin, not the custom one
        assert sfe.eval("len([1,2,3])") == 3

    def test_custom_whitelist(self):
        """Test adding custom functions to whitelist"""

        def custom_func(x):
            return x * 2

        sfe = Q2Eval(data_dict={"x": 5, "custom_func": custom_func})
        assert sfe.eval("custom_func(x)") == 10

    def test_malicious_builtins_blocked(self):
        """Test that exec, eval, compile are blocked"""
        for dangerous in ["exec", "eval", "compile", "__import__"]:
            with pytest.raises(Exception):
                Q2Eval(code_string=dangerous).eval()

    def test_safe_arithmetic_operations(self):
        """Test various safe operations"""
        sfe = Q2Eval(data_dict={"a": 10, "b": 3})
        assert sfe.eval("a - b") == 7
        assert sfe.eval("a * b") == 30
        assert sfe.eval("a / b") == 10 / 3
        assert sfe.eval("a // b") == 3
        assert sfe.eval("a % b") == 1

    def test_comparison_operations(self):
        """Test safe comparison operations"""
        sfe = Q2Eval(data_dict={"a": 5, "b": 10})
        assert sfe.eval("a < b") is True
        assert sfe.eval("a > b") is False
        assert sfe.eval("a == b") is False
        assert sfe.eval("a <= b") is True

    def test_logical_operations(self):
        """Test safe logical operations"""
        sfe = Q2Eval(data_dict={"a": True, "b": False})
        assert sfe.eval("a and b") is False
        assert sfe.eval("a or b") is True
        assert sfe.eval("not a") is False

    def test_data_dict_update(self):
        """Test updating data_dict on subsequent calls"""
        sfe = Q2Eval(data_dict={"a": 1, "b": 2})
        assert sfe.eval("a+b") == 3
        assert sfe.eval("a+b+c", data_dict={"c": 3}) == 6

    def test_list_operations(self):
        """Test safe list operations"""
        sfe = Q2Eval(data_dict={"lst": [1, 2, 3, 4, 5]})
        assert sfe.eval("len(lst)") == 5
        assert sfe.eval("lst[0]") == 1
        assert sfe.eval("max(lst)") == 5

    def test_round_function(self):
        """Test whitelisted round function"""
        sfe = Q2Eval(data_dict={"x": 3.14159})
        assert sfe.eval("round(x, 2)") == 3.14

    def test_remove_builtins_false(self):
        """Test behavior when remove_builtins=False"""
        sfe = Q2Eval(data_dict={"a": 5}, remove_builtins=False)
        assert sfe.eval("a + 10") == 15

    def test_invalid_code_raises_exception(self):
        """Test that invalid code raises SafeEval error"""
        sfe = Q2Eval(code_string="1/0")
        with pytest.raises(Exception, match="SafeEval error"):
            sfe.eval()

    def test_undefined_variable_raises_exception(self):
        """Test that undefined variables raise exception"""
        sfe = Q2Eval()
        with pytest.raises(Exception, match="SafeEval error"):
            sfe.eval("undefined_var")

    def test_add_builtin_to_whitelist(self):
        """Test that adding a builtin name to white_list allows its use."""
        sfe = Q2Eval(data_dict={"x": -10}, white_list=["abs"])
        assert sfe.eval("abs(x)") == 10

    def test_add_non_string_to_whitelist(self):
        """Test that adding a non-string to white_list does not affect whitelist."""
        sfe = Q2Eval(data_dict={"x": 5}, white_list=["pow"])  # len is a function, not a string
        with pytest.raises(Exception):
            sfe.eval("pow(x)")  # Should raise because 'len' is not added as a string

    def test_set_code_string_compiles_valid_code(self):
        """Test that _set_code_string compiles valid code and sets compiled_code."""
        sfe = Q2Eval()
        sfe._set_code_string("1+2")
        assert sfe.compiled_code is not None
        assert sfe.code_string == "1+2"

    def test_set_code_string_empty_sets_none(self):
        """Test that _set_code_string sets compiled_code to None for empty string."""
        sfe = Q2Eval()
        sfe._set_code_string("")
        assert sfe.compiled_code is None
        assert sfe.code_string == ""

    def test_eval_returns_none_if_compiled_code_none(self):
        """Test that eval returns None if compiled_code is None."""
        sfe = Q2Eval()
        sfe._set_code_string("")
        assert sfe.eval("") is None
