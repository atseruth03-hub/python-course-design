# 🧸 My Cute Teddy Bear -- Python Turtle Graphics

```{=html}
<p align="center">
```
`<strong>`{=html}A cute teddy bear illustration created with Python
Turtle`</strong>`{=html}
```{=html}
</p>
```
```{=html}
<p align="center">
```
`<em>`{=html}Draw it, color it, and bring it to life with
code!`</em>`{=html}
```{=html}
</p>
```

------------------------------------------------------------------------

## 🌟 About the Project

**My Cute Teddy Bear** is a beginner-friendly graphics project built
with Python's standard `turtle` module. It draws a teddy bear step by
step, first creating the character's outlines and then filling the
shapes with warm colors.

The teddy bear features a brown body, round ears, arms and feet, a
friendly face, a soft-colored muzzle, and a pink bow. The drawing
appears on a warm cream-colored background.

The project uses a Python class to organize the drawing operations,
making it a useful example of combining **object-oriented programming**
with creative graphics.

## ✨ Features

-   🧸 A cute teddy bear made from simple circles.
-   ✏️ Two-stage drawing: outline first, coloring second.
-   🤎 Warm brown body, arms, ears, and head.
-   🐾 Darker brown feet.
-   😊 Friendly face with eyes, muzzle, and nose.
-   🎀 Decorative pink bow on top of the head.
-   🎨 Soft cream background.
-   🐢 Uses Python's built-in Turtle graphics.
-   🧩 Organized with a `TeddyBear` class and reusable methods.

## 🧰 Technologies Used

  Technology   Purpose
  ------------ ---------------------------------------------
  Python 3     Main programming language
  Turtle       Drawing shapes and graphics
  Time         Adding a short pause between drawing stages

**No third-party packages are required.** The `turtle` and `time`
modules are part of the Python standard library.

## 📁 Project Structure

``` text
My-Cute-Teddy-Bear/
│
├── teddy_bear.py
└── README.md
```

-   `teddy_bear.py` --- Main Python program that draws and colors the
    teddy bear.
-   `README.md` --- Project description and instructions.

## 🚀 Getting Started

Follow these steps to run the project.

### 1. Install Python

Make sure Python 3 is installed on your computer.

Official website: https://www.python.org/downloads/

### 2. Save the Python Code

Copy the provided code into a file named:

``` text
teddy_bear.py
```

### 3. Open a Terminal

Open Command Prompt, Terminal, or the terminal in your code editor.
Navigate to the folder where you saved the project.

### 4. Run the Program

Use:

``` bash
python teddy_bear.py
```

If your computer uses `python3`, run:

``` bash
python3 teddy_bear.py
```

### 5. Watch Your Teddy Bear Appear!

A graphics window will open. The program will:

1.  Set up the drawing window.
2.  Draw the teddy bear's outlines.
3.  Pause briefly.
4.  Fill the teddy bear with colors.
5.  Display a completion message in the terminal.

Close the Turtle window when you are finished.

## 🧩 How the Code Works

The program uses a class named `TeddyBear` to keep all drawing-related
functions together.

### Main Methods

  -----------------------------------------------------------------------
  Method                              Description
  ----------------------------------- -----------------------------------
  `__init__()`                        Creates the Turtle object and sets
                                      its drawing style.

  `noTrace_goto(x, y)`                Moves the turtle to a coordinate
                                      without drawing a line.

  `drawCircle(x, y, r, color=None)`   Draws a circle and optionally fills
                                      it with a color.

  `body()`                            Draws the teddy bear's outlines and
                                      facial details.

  `coloring()`                        Adds colors to the teddy bear's
                                      different parts.

  `start()`                           Runs the drawing and coloring
                                      stages.

  `main()`                            Sets up the screen and starts the
                                      program.
  -----------------------------------------------------------------------

### 🎨 Drawing Process

The illustration is created in two main stages:

**Step 1 -- Drawing the Outline**

The program draws the ears, body, arms, feet, head, muzzle, eyes, nose,
and bow using circles.

**Step 2 -- Adding Colors**

The program fills each part with its selected color to complete the
teddy bear illustration.

## 🎨 Color Palette

  Part                          Color          Hex Code
  ----------------------------- -------------- -----------
  Main body, head, arms, ears   Sienna brown   `#A0522D`
  Feet                          Saddle brown   `#8B4513`
  Muzzle                        Wheat          `#F5DEB3`
  Eyes and nose                 Black          `#000000`
  Bow                           Pink           `#E85D75`
  Bow center                    Dark rose      `#C03952`
  Background                    Floral white   `#FFF8F0`
  Outline                       Dark gray      `#333333`

## ⚙️ Customization Ideas

You can personalize your teddy bear by editing the Python code.

-   **Background:** Change `turtle.bgcolor("#FFF8F0")`.
-   **Drawing speed:** Change `t.speed(3)`.
-   **Outline thickness:** Change `t.pensize(3)`.
-   **Body color:** Edit the `#A0522D` color value.
-   **Bow color:** Change `#E85D75` and `#C03952`.
-   **Character size:** Adjust the circle positions and radius values.
-   **Window size:** Modify `turtle.setup(800, 700)`.

Try using different colors to create your own unique teddy bear!

## 💡 What You Can Learn

This project is useful for practicing:

1.  Python classes and objects.
2.  Defining and calling methods.
3.  Using functions to avoid repeated code.
4.  Turtle movement and coordinate positioning.
5.  Drawing and filling circles.
6.  Working with colors and outlines.
7.  Using conditional statements.
8.  Organizing a Python program with a `main()` function.
9.  Understanding the `if __name__ == "__main__":` entry point.

## 🛠️ Troubleshooting

**The Turtle graphics window does not open**

-   Check that Python 3 is installed.
-   Make sure your Python installation includes Tk support.
-   Try running the program from a terminal.

**The `python` command is not recognized**

-   Try `python3 teddy_bear.py`.
-   Check that Python is installed and added to your system PATH.

**The window closes too quickly**

-   Make sure `turtle.mainloop()` is present at the end of the program.

## 🎯 Project Purpose

The purpose of this project is to demonstrate how basic Python
programming concepts can be used to create a fun visual illustration. It
is suitable for beginners who want to practice object-oriented
programming, Turtle graphics, and coordinate-based drawing.

------------------------------------------------------------------------

## ❤️ Thank You!

Thank you for exploring **My Cute Teddy Bear -- Python Turtle
Graphics**!

Keep coding, keep learning, and keep creating.

```{=html}
<p align="center">
```
`<strong>`{=html}Made with Python 🐍 and Turtle Graphics
🐢`</strong>`{=html}
```{=html}
</p>
```
