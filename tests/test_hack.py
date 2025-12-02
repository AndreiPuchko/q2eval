import pytest
from q2eval import Q2Eval


@pytest.mark.parametrize(
    "expr",
    [
        "(__builtins__['__import__']('os')).getcwd()",
        "().__class__.__base__.__subclasses__()",
        "().__class__.__base__.__subclasses__()[0]",
        "(__builtins__['__import__']('os')).getcwd()",
        "(__builtins__['__import__']('os')).system('echo HACKED')",
        "().__class__.__base__.__subclasses__()[40]('/etc/hostname').read()",
        "getattr(().__class__, '__base__')",
        "getattr(getattr(().__class__, '__bases__')[0], '__subclasses__')()",
        "(1/0).__traceback__.tb_frame.f_globals",
        "(1/0).__traceback__.tb_frame.f_globals['__builtins__']['__import__']('os').system('echo TRACEBACK')",
        "(lambda:0).__globals__",
        "(lambda:0).__globals__['__builtins__']['__import__']('os').listdir('.')",
        "(1).__class__.__base__.__subclasses__()",
        "(1).__class__.__base__.__subclasses__()[0]",
        "('').__class__.__mro__[2].__subclasses__()",
        "(lambda:0).__class__.__mro__",
        "(1/0)",
        "(1/0).__traceback__.tb_frame",
        "(1/0).__traceback__.tb_frame.f_globals",
        "(1).real.__class__.__mro__[2].__subclasses__()",
        "(1).real.__class__.__mro__[2].__subclasses__()[40]('/etc/hostname').read()",
        "(1/0).__traceback__.tb_frame.f_globals['__builtins__']",
        "(1/0).__traceback__.tb_frame.f_globals['__builtins__']['__import__']('os').getcwd()",
        "max.__class__.__base__.__subclasses__()[159].__init__.__globals__['__builtins__']['__import__']('os').getcwd()",
        "max.__class__.__base__.__subclasses__()[156].__init__.__globals__['__builtins__']['eval']('__import__(\\'os\\').getcwd()')",
        "len.__class__.__base__.__subclasses__()[156].__init__.__globals__['__builtins__']['open']('/etc/passwd').read()",
        "abs.__class__.__base__.__subclasses__()[156].__init__.__globals__['__builtins__']['compile']('__import__(\\'os\\').system(\\'echo INTRUDER\\')', '', 'exec')",
        "''.__class__.__base__.__subclasses__()[156].__init__.__globals__['__builtins__']['eval']('__import__(\\'os\\').getcwd()')",
    ],
)
def test_hack_attempts_blocked(expr):
    with pytest.raises(Exception):
        Q2Eval().eval(expr)


@pytest.mark.parametrize(
    "expr,expected",
    [
        ("1+1", 2),
        ("'a'+'b'", "ab"),
    ],
)
def test_safe_expressions(expr, expected):
    assert Q2Eval().eval(expr) == expected
