# Reflection

Name:

Answer each question in 1–2 sentences.

**1. How many bugs did your tests catch in your first bug hunt, and how many at the end?**

> My first successful bug hunt caught 8 of 11 bugs, and at the end my tests caught all 11 of 11.

**2. Pick one bug your first tests missed. What kind of input did you not think of, and which test did you add to catch it?**

> I missed the "str of whole numbers" bug because my old test did float division on the raw numerator and denominator and never called `str()` on a `Rational`, so I was testing Python instead of my class. I rewrote `test_string_whole` to assert `str(Rational(2, 1)) == "2"`, `str(Rational(0, 5)) == "0"` and `str(Rational(-4, 2)) == "-2"`.
