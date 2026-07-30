"""
Expert System Shell - Starter Code
An Introduction to How AI Systems Reason with Rules
"""

class ExpertSystem:
    def __init__(self):
        # Rules: dictionary mapping condition -> conclusion
        # Example: {"fever AND cough": "check_flu"}
        self.rules = {}
        
        # Facts: set of known true statements
        # Example: {"fever", "cough", "high_temp"}
        self.facts = set()
        
        # Trace: record of what was derived (for explanation)
        self.trace = []
    
    def add_rule(self, condition, conclusion):
        """Add a rule: IF condition THEN conclusion"""
        self.rules[condition] = conclusion
    
    def add_fact(self, fact):
        """Add a known fact."""
        self.facts.add(fact)
    
    # ========== TODO: IMPLEMENT THESE (Exercises 1-5) ==========
    
    # EXERCISE 1: Get Required Facts
    def get_required_facts(self, condition):
        """
        Extract the required facts from a condition string.
        
        Input: "fever AND cough"
        Output: {"fever", "cough"}
        
        Input: "test_positive"
        Output: {"test_positive"}
        
        Hint: Use split(" AND ") and convert to a set.
        """
        # april 7 - split by " AND " and wrap it in set(), pretty easy
        # i tried split("AND") first without the spaces and it was giving me
        # " cough" with a space in front so the set was wrong, fixed it
        
        parts = condition.split(" AND ")
        return set(parts)
    
    # EXERCISE 2: Check Condition
    def check_condition(self, condition):
        """
        Check if a condition is satisfied by current facts.
        
        Condition            Facts              Output
        "fever AND cough"    {fever, cough}     True
        "fever AND cough"    {fever}            False
        "A"                  {A, B, C}          True
        
        Hint: Use issubset(), returns True if all required facts are in known facts.
        """
        # april 7 - call get_required_facts then use issubset
        # i kept writing self.facts.issubset(required) and getting the wrong answer
        # its required.issubset(self.facts) - the smaller set goes first i think
        
        required = self.get_required_facts(condition)
        return required.issubset(self.facts)
    
    # EXERCISE 3: Apply Rule
    def apply_rule(self, condition, conclusion):
        """
        Apply Modus Ponens to one rule.
        
        Condition    Conclusion    Facts      Output    New Facts
        "A"          "B"           {A}        True      {A, B}
        "A"          "B"           {A, B}     False     {A, B} (no change)
        "A AND B"    "C"           {A}        False     {A} (condition not met)
        
        The function should:
        1. Check if condition is satisfied
        2. Check if conclusion is NOT already in facts
        3. If both true: add conclusion, return True
        4. Otherwise: return False
        
        Also add to self.trace when a rule fires:
            self.trace.append(f"{condition} → {conclusion}")
        """
        # april 10 - check condition is met AND conclusion isnt already there
        # then add it and return True, otherwise False
        # forgot the second check at first, forward_chain was looping forever
        
        if self.check_condition(condition) and conclusion not in self.facts:
            self.facts.add(conclusion)
            self.trace.append(f"{condition} → {conclusion}")
            return True
        
        return False
    
    # EXERCISE 4: Forward Chain
    def forward_chain(self):
        """
        Repeatedly apply all rules until no new facts can be derived.
        
        Rules                    Initial Facts      Final Facts
        A->B, B->C, C->D          {A}                {A, B, C, D}
        fever AND cough->flu      {fever, cough}     {fever, cough, flu}
        
        Hint: Use a while loop that continues as long as any rule fires.
        
        Algorithm:
        1. changed = True
        2. WHILE changed:
           a. changed = False
           b. FOR each rule (condition, conclusion):
              - IF apply_rule(condition, conclusion) returns True:
                - changed = True
        3. When loop ends, we've reached "fixpoint"
        """
        # april 10 - keep looping through all the rules until nothing new gets added
        # the algorithm in the docstring is pretty clear once you slow down and read it
        # changed starts True so we enter the loop, then gets set to False each round
        # if any rule fires we flip it back to True and go again
        
        changed = True
        while changed:
            changed = False
            for condition, conclusion in self.rules.items():
                if self.apply_rule(condition, conclusion):
                    changed = True
    
    # EXERCISE 5: Explain
    def explain(self):
        """
        Print the inference trace showing what was derived.
        
        Trace                    Output
        ["A -> B", "B -> C"]       Prints each step
        
        Should print:
        === Inference Trace ===
          A -> B
          B -> C
        Final facts: {A, B, C}
        """
        # april 11 - just loop through trace and print each step
        
        print("=== Inference Trace ===")
        for step in self.trace:
            print(" ", step)
        print("Final facts:", self.facts)


# ============================================================
# EXERCISE 6: Full Simulation (PROVIDED - DO NOT MODIFY)
# ============================================================
# Once exercises 1-5 pass, run the full simulation to see 
# everything work together. You should see ✓ for each passing 
# exercise. When all exercises pass, you'll see a congratulations 
# message and the full simulation will run automatically.

def full_simulation():
    """Run a complete expert system simulation."""
    print("\n" + "=" * 50)
    print("FULL SIMULATION: Medical Diagnosis")
    print("=" * 50)
    
    expert = ExpertSystem()
    
    # Knowledge base
    expert.add_rule("fever AND cough", "check_flu")
    expert.add_rule("check_flu AND high_temp", "flu_positive")
    expert.add_rule("flu_positive", "prescribe_rest")
    
    # Initial facts (patient symptoms)
    expert.add_fact("fever")
    expert.add_fact("cough")
    expert.add_fact("high_temp")
    
    print(f"Initial symptoms: {expert.facts}")
    print(f"Rules: {list(expert.rules.keys())}")
    print()
    
    # Run inference
    expert.forward_chain()
    expert.explain()
    
    # Verify result
    if "prescribe_rest" in expert.facts:
        print("\n✓ Diagnosis complete: Patient should rest!")
    else:
        print("\n✗ Something went wrong in the inference chain.")


# ============================================================
# TEST FUNCTIONS (DO NOT MODIFY)
# ============================================================
def test_exercise_1():
    """Test get_required_facts"""
    expert = ExpertSystem()
    tests = [
        ("fever AND cough", {"fever", "cough"}),
        ("test_positive", {"test_positive"}),
        ("A AND B AND C", {"A", "B", "C"}),
    ]
    for condition, expected in tests:
        result = expert.get_required_facts(condition)
        if result != expected:
            return False, f"get_required_facts('{condition}') = {result}, expected {expected}"
    return True, "Exercise 1 passed"


def test_exercise_2():
    """Test check_condition"""
    expert = ExpertSystem()
    expert.facts = {"fever", "cough"}
    
    tests = [
        ("fever AND cough", {"fever", "cough"}, True),
        ("fever AND cough", {"fever"}, False),
        ("A", {"A", "B", "C"}, True),
    ]
    for condition, facts, expected in tests:
        expert.facts = facts
        result = expert.check_condition(condition)
        if result != expected:
            return False, f"check_condition('{condition}', {facts}) = {result}, expected {expected}"
    return True, "Exercise 2 passed"


def test_exercise_3():
    """Test apply_rule"""
    # Test 1: Should fire
    expert1 = ExpertSystem()
    expert1.facts = {"A"}
    result1 = expert1.apply_rule("A", "B")
    if not result1 or "B" not in expert1.facts:
        return False, "apply_rule should add B when A is present"
    
    # Test 2: Should not fire (conclusion exists)
    expert2 = ExpertSystem()
    expert2.facts = {"A", "B"}
    result2 = expert2.apply_rule("A", "B")
    if result2:
        return False, "apply_rule should return False when conclusion already exists"
    
    # Test 3: Should not fire (condition not met)
    expert3 = ExpertSystem()
    expert3.facts = {"A"}
    result3 = expert3.apply_rule("A AND B", "C")
    if result3:
        return False, "apply_rule should return False when condition not met"
    
    return True, "Exercise 3 passed"


def test_exercise_4():
    """Test forward_chain"""
    expert = ExpertSystem()
    expert.add_rule("A", "B")
    expert.add_rule("B", "C")
    expert.add_rule("C", "D")
    expert.add_fact("A")
    
    expert.forward_chain()
    
    expected = {"A", "B", "C", "D"}
    if expert.facts != expected:
        return False, f"forward_chain produced {expert.facts}, expected {expected}"
    
    return True, "Exercise 4 passed"


def test_exercise_5():
    """Test explain"""
    import io
    import sys
    
    expert = ExpertSystem()
    expert.trace = ["A → B", "B → C"]
    expert.facts = {"A", "B", "C"}
    
    # Capture output
    old_stdout = sys.stdout
    sys.stdout = io.StringIO()
    expert.explain()
    output = sys.stdout.getvalue()
    sys.stdout = old_stdout
    
    if "A → B" not in output or "B → C" not in output:
        return False, "explain() should print the trace"
    
    return True, "Exercise 5 passed"


def run_tests():
    """Run all tests and show results."""
    print("=" * 50)
    print("RUNNING TESTS")
    print("=" * 50)
    
    tests = [
        ("Exercise 1: Get Required Facts", test_exercise_1),
        ("Exercise 2: Check Condition", test_exercise_2),
        ("Exercise 3: Apply Rule", test_exercise_3),
        ("Exercise 4: Forward Chain", test_exercise_4),
        ("Exercise 5: Explain", test_exercise_5),
    ]
    
    all_passed = True
    for name, test_func in tests:
        try:
            passed, message = test_func()
            status = "✓" if passed else "✗"
            print(f"{status} {name}: {message}")
            if not passed:
                all_passed = False
        except Exception as e:
            print(f"✗ {name}: Error - {e}")
            all_passed = False
    
    print("=" * 50)
    
    if all_passed:
        print("\n Congratulations! All exercises passed!")
        print("Running full simulation...\n")
        full_simulation()
    else:
        print("\n⚠️  Some exercises need work. Keep going!")
    
    return all_passed


# ============================================================
# REFLECTION QUESTIONS
# ============================================================
"""
Please answer based on your own experience working on this project. Short, specific answers are preferred.

1. In your own words, explain how Modus Ponens works in your 
   inference engine.

YOUR ANSWER:
Modus Ponens is just: if a rule says "if A then B" and A is already true,
then B has to be true too. In my code apply_rule() does this, it checks if the condition
is satisfied by the current facts and if it is, it adds the conclusion as a new fact.
What I thought was cool is that once you add a new fact it can trigger other rules,
so you can go from just having "fever" and "cough" all the way to "prescribe_rest"
just by chaining rules together.


2. What happens if two rules could both fire at the same time? 
   How might a real expert system handle this? 
   (Research: "conflict resolution" in expert systems)

YOUR ANSWER:
In my implementation they'd both just fire since im looping through all rules every round,
whichever one comes first in the dictionary goes first. I looked up conflict resolution
and apparently real expert systems have different strategies for this, like some prioritize
more specific rules over general ones, others prefer rules that match the most recently
added facts (called recency). Some systems just let the programmer set priorities manually.
It seems like it depends a lot on what the system is being used for.


3. What is a "fixpoint" and why does the forward chaining loop 
   eventually stop?

YOUR ANSWER:
A fixpoint is basically when no new facts can be added, you go through every rule and
nothing fires. The loop stops because you can only ever add facts, never remove them,
and there are only so many possible conclusions in the rules. So eventually either a rule's
conclusion is already in the facts or its conditions just aren't met, and apply_rule
returns False every time, so changed never becomes True and the while loop exits.


4. Can this system handle OR in conditions? What would 
   need to change?

YOUR ANSWER:
No it can't right now, it only splits on AND. The easiest fix i can think of would be
to just add duplicate rules, like if you want "A OR B → C" you'd just add "A → C"
and "B → C" as two separate rules and either one could fire. If you actually wanted to
parse OR inside the condition string you'd have to change get_required_facts and
check_condition to handle it, like checking if ANY fact matches instead of ALL of them.


5. Describe one challenge or bug you encountered while completing 
   this mini-project, how it appeared in your code (e.g., error message or unexpected output), and how you resolved it.

YOUR ANSWER:
In apply_rule I forgot to check whether the conclusion was already in the facts before
adding it. So it would keep returning True even when nothing was actually new, which meant
forward_chain just looped forever and my program hung. Took me a bit to figure out what
was wrong, I eventually just added print statements to see what was happening and realized
it was firing the same rule over and over. Once I added the "conclusion not in self.facts"
check it stopped.


6. List your collaborator(s) if you have done this project with 
   a group member.

YOUR ANSWER:
I worked on this project alone.

"""
# ============================================================
# MAIN
# ============================================================
if __name__ == "__main__":
    run_tests()