import streamlit as st

st.header("For Loop Concept")
st.subheader("What is a For Loop?")
st.write("""
A **for loop** is used when you want to repeat a block of statements **a fixed number of times**
or for **each item in a sequence** like a list, string, or range.

It automatically:
1. Picks the next value one by one
2. Runs the block of code for each value
3. Stops when all values are finished
""")

st.subheader("Where do we use it?")
st.write("""
We use for loops when:

- We know **how many times** the loop should run  
- We want to **process each character** of a string  
- We want to **access every element** in a list  
- We want to repeat an action for a **range of numbers**  
""")

st.subheader("Real-life example (Conceptually)")
st.write("""
Imagine you have **10 apples** and you want to **wash all of them**.
You wash the 1st, then the 2nd, then the 3rd ... until the 10th apple.

That is exactly how a **for loop** works —  
it repeats the same task for every item in a group.
""")


st.divider()
st.markdown("### Example 1 — Print numbers from 1 to 10")
code1 = """
for i in range(1, 11):
    print(i)
"""
st.code(code1, language="python")

st.write("**Output:**")
for i in range(1, 11):
    st.write(i)

st.divider()
st.markdown("### Example 2 — Print each character in a string")
code2 = """
text = "VATSALYA"
for i in text:
    print(i)
"""
st.code(code2, language="python")

st.write("**Output:**")
text = "VATSALYA"
for i in text:
    st.write(i)
st.divider()
st.markdown("### Example 3 — Multiplication Table of 5")

code3 = """
for i in range(1, 11):
    print(5, "x", i, "=", 5*i)
"""
st.code(code3, language="python")

st.write("**Output:**")
for i in range(1, 11):
    st.write(5, "x", i, "=", 5*i)

