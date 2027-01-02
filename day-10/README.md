# Day 10: make a photo out of one word (modules)

A module is just a Python file. `words.py` holds the photo code, and `main.py` borrows it with `import`.

## Try it

1. Put `words.py`, `main.py` and your photo in the same folder. Name the photo `mom.jpg`.
2. It looks best if you remove the photo's background first, so it is a person on black.
3. Install Pillow (Google Colab already has it): `pip install pillow`
4. Run `python3 main.py`. Your picture is saved as `words.png`.

Change `"MOM"` in `main.py` to any word.

## One trap

Never name your own file `random.py`, or after any other library. Python opens your file instead of the real one.

## Practice

Put one function in a file of your own and use it from another file.
