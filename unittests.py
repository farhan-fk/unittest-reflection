"""
Replacement for dlai-grader unittests
This provides the same interface but uses standard Python only
"""

from types import FunctionType
from typing import List

# Test framework (replaces dlai_grader.grading)
class TestCase:
    """Represents a single test case with pass/fail status and feedback."""
    def __init__(self):
        self.failed = False
        self.msg = ""
        self.want = None
        self.got = None

def print_feedback(cases: List[TestCase]):
    """Print formatted feedback for all test cases."""
    passed = sum(1 for c in cases if not c.failed)
    total = len(cases)
    
    print("\n" + "="*60)
    print("📊 TEST RESULTS")
    print("="*60)
    
    for i, case in enumerate(cases, 1):
        if case.failed:
            print(f"\n❌ Test {i}: FAILED")
            print(f"   Message: {case.msg}")
            if case.want is not None:
                print(f"   Expected: {case.want}")
            if case.got is not None:
                print(f"   Got: {case.got}")
        else:
            print(f"\n✅ Test {i}: PASSED")
            if case.msg:
                print(f"   {case.msg}")
    
    print("\n" + "="*60)
    print(f"Score: {passed}/{total} tests passed")
    score_percentage = (passed / total) * 100
    print(f"Grade: {score_percentage:.1f}%")
    print("="*60 + "\n")


# Test inputs (same as original)
_DRAFT_IN = "x"
_DRAFT_TXT = "A" * 120
_FEEDBACK = "B" * 60


# Test 1: generate_draft
def test_generate_draft(learner_func):
    """Test the student's generate_draft function."""
    cases = []
    
    # Type check
    t = TestCase()
    if not isinstance(learner_func, FunctionType):
        t.failed = True
        t.msg = "generate_draft has incorrect type"
        t.want = FunctionType
        t.got = type(learner_func)
        cases.append(t)
        print_feedback(cases)
        return
    cases.append(t)
    
    # Execution test
    t = TestCase()
    try:
        out = learner_func(_DRAFT_IN)
    except Exception as e:
        t.failed = True
        t.msg = f"generate_draft raised {type(e).__name__}: {e}"
        t.want = "no exception"
        t.got = str(e)
        cases.append(t)
        print_feedback(cases)
        return
    cases.append(t)
    
    # Must return str
    t = TestCase()
    if not isinstance(out, str):
        t.failed = True
        t.msg = "generate_draft must return a str"
        t.want = str
        t.got = type(out)
        cases.append(t)
        print_feedback(cases)
        return
    cases.append(t)
    
    # Length > 100
    t = TestCase()
    if len(out) <= 100:
        t.failed = True
        t.msg = f"generate_draft must return text with length > 100 (got {len(out)})"
        t.want = "> 100 chars"
        t.got = len(out)
    cases.append(t)
    
    print_feedback(cases)


# Test 2: reflect_on_draft
def test_reflect_on_draft(learner_func):
    """Test the student's reflect_on_draft function."""
    cases = []
    
    # Type check
    t = TestCase()
    if not isinstance(learner_func, FunctionType):
        t.failed = True
        t.msg = "reflect_on_draft has incorrect type"
        t.want = FunctionType
        t.got = type(learner_func)
        cases.append(t)
        print_feedback(cases)
        return
    cases.append(t)
    
    # Execution test
    t = TestCase()
    try:
        out = learner_func(_DRAFT_TXT)
    except Exception as e:
        t.failed = True
        t.msg = f"reflect_on_draft raised {type(e).__name__}: {e}"
        t.want = "no exception"
        t.got = str(e)
        cases.append(t)
        print_feedback(cases)
        return
    cases.append(t)
    
    # Must return str
    t = TestCase()
    if not isinstance(out, str):
        t.failed = True
        t.msg = "reflect_on_draft must return a str"
        t.want = str
        t.got = type(out)
    cases.append(t)
    
    print_feedback(cases)


# Test 3: revise_draft
def test_revise_draft(learner_func):
    """Test the student's revise_draft function."""
    cases = []
    
    # Type check
    t = TestCase()
    if not isinstance(learner_func, FunctionType):
        t.failed = True
        t.msg = "revise_draft has incorrect type"
        t.want = FunctionType
        t.got = type(learner_func)
        cases.append(t)
        print_feedback(cases)
        return
    cases.append(t)
    
    # Execution test
    t = TestCase()
    try:
        out = learner_func(_DRAFT_TXT, _FEEDBACK)
    except Exception as e:
        t.failed = True
        t.msg = f"revise_draft raised {type(e).__name__}: {e}"
        t.want = "no exception"
        t.got = str(e)
        cases.append(t)
        print_feedback(cases)
        return
    cases.append(t)
    
    # Must return str
    t = TestCase()
    if not isinstance(out, str):
        t.failed = True
        t.msg = "revise_draft must return a str"
        t.want = str
        t.got = type(out)
        cases.append(t)
        print_feedback(cases)
        return
    cases.append(t)
    
    # Length > 100
    t = TestCase()
    if len(out) <= 100:
        t.failed = True
        t.msg = f"revise_draft must return text with length > 100 (got {len(out)})"
        t.want = "> 100 chars"
        t.got = len(out)
    cases.append(t)
    
    print_feedback(cases)
