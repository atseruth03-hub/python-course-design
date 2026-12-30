# ⏰ Python Clock -- Python Turtle Graphics

<p align="center">
<strong>A live analog clock drawn with Python Turtle</strong>
</p>

<p align="center">
<em>Watch the time tick in real time, one line of code at a time!</em>
</p>

------------------------------------------------------------------------

## 🌟 About the Project

**Python Clock** is a small graphics project built with Python's standard
`turtle` module. It draws a complete clock face -- sixty minute marks, the
numbers 12, 3, 6 and 9 -- and then puts three hands on it that follow the
real time.

The interesting part is that nothing is redrawn by hand: every 100
milliseconds the program reads the current time with `datetime`, converts
it into three angles, and rotates the hour, minute and second hands. The
current weekday and date are written directly inside the dial, so the
window is both a clock and a calendar.

To make the angles easy to reason about, the program switches the turtle
to `mode('logo')`: the zero degree direction points up (12 o'clock) and
the angles increase clockwise, exactly like a real clock.

## ✨ Features

- ⏰ A real analog clock face with 60 minute marks.
- 🔢 Large marks every five minutes, small dots for the others.
- 🕛 The numerals 12, 3, 6 and 9 placed around the dial.
- 🕐 Three hands -- hour, minute and second -- that move continuously.
- 🔁 The display refreshes every 100 ms with `turtle.ontimer()`.
- 📅 Today's date (`2026年12月31日`) shown inside the clock.
- 🗓️ Today's weekday (`星期一` ... `星期日`) shown above the hands.
- 🧭 Clockwise angles thanks to `turtle.mode('logo')`.
- ✏️ Custom hand shapes built as polygons and registered as turtle shapes.
- ⚡ `tracer(False)` while the text is written, so the face does not
  flicker.
- 🐢 Uses only Python's built-in modules.

## 🧰 Technologies Used

| Technology | Purpose |
|------------|---------|
| Python 3 | Main programming language |
| Turtle | Drawing the dial, the hands and the text |
| Datetime | Reading the current time, date and weekday |

**No third-party packages are required.** Both modules belong to the
Python standard library.

## 📁 Project Structure

``` text
Python-Clock/
│
├── python_clock.py
└── README.md
```

-   `python_clock.py` --- Main program that draws the clock and updates
    the hands.
-   `README.md` --- Project description and instructions.

## 🚀 Getting Started

Follow these steps to run the project.

### 1. Install Python

Make sure Python 3 is installed on your computer.

Official website: https://www.python.org/downloads/

### 2. Save the Python Code

Copy the provided code into a file named:

``` text
python_clock.py
```

### 3. Open a Terminal

Open Command Prompt, Terminal, or the terminal of your code editor, then
navigate to the folder where you saved the file.

### 4. Run the Program

Use:

``` bash
python python_clock.py
```

If your computer uses `python3`, run:

``` bash
python3 python_clock.py
```

### 5. Watch the Clock Run!

A graphics window opens and the clock starts immediately. The program
will:

1.  Switch the turtle to logo mode (0° = 12 o'clock).
2.  Build the three hand shapes.
3.  Draw the clock face, the marks and the numerals.
4.  Write the weekday and the date inside the dial.
5.  Re-aim the hands every 100 ms, forever, until you close the window.

Close the Turtle window to stop the program.

## 🧩 How the Code Works

### Main Functions

| Function | Description |
|----------|-------------|
| `move(distance)` | Moves the turtle forward with the pen lifted, so no line is drawn. |
| `createHand(name, length)` | Builds a thin polygon of the given length and registers it as a turtle shape. |
| `createClock(radius)` | Draws the 60 marks of the dial with a loop and one `right(6)` per mark. |
| `getWeekday(today)` | Returns the Chinese name of the weekday from `today.weekday()`. |
| `getDate(today)` | Returns the date formatted as `年/月/日`. |
| `startTick(...)` | Computes the three angles, turns the hands, writes the labels and schedules the next tick. |
| `start()` | Sets up the window, the shapes and the face, then enters `turtle.mainloop()`. |

### ⏱️ How the Hands Move

The current time is read once per tick:

``` python
second = today.second + today.microsecond * 1e-6
minute = today.minute + second / 60.
hour   = (today.hour + minute / 60) % 12
```

Adding the fraction of the smaller unit makes the hands move smoothly
instead of jumping. Each value is then turned into an angle:

-   the second hand: `6 * second` degrees (360° / 60 s),
-   the minute hand: `6 * minute` degrees,
-   the hour hand: `12 * hour` degrees (360° / 12 h), after
    `% 12` so that 13 o'clock becomes 1.

Because the turtle is in logo mode, `setheading(0)` points to 12 o'clock
and `setheading(90)` points to 3 o'clock, so the angle can be given
directly to `setheading()`.

### 🖌️ Custom Hand Shapes

A hand is not a line but a registered polygon:

1.  `begin_poly()` starts recording the outline.
2.  The turtle walks forward by the length of the hand.
3.  `end_poly()` and `get_poly()` give back the shape.
4.  `register_shape(name, hand)` makes it available as
    `turtle.shape(name)`.

`shapesize(1, 1, 3)` then keeps the length and sets an outline of three
pixels, so the hands look thick without being wide.

### ✍️ Writing Around the Dial

The `printer` turtle is hidden and only writes text. Instead of absolute
coordinates it uses small relative moves -- `forward(65)`,
`forward(120)`, `back(250)` ... -- so the labels follow the dial as long
as the radius stays the same. The text block is redrawn on every tick
with `tracer(False)`, which prevents the flicker that would appear if the
screen were refreshed while the old text is still there.

## 🎨 Clock Face Settings

| Element | Value |
|---------|-------|
| Dial radius | `160` pixels |
| Major mark length | `20` pixels (every fifth mark) |
| Minor mark | `dot(5)` |
| Outline width | `pensize(7)` |
| Second hand | `150` pixels |
| Minute hand | `125` pixels |
| Hour hand | `85` pixels |
| Hand outline | `shapesize(1, 1, 3)` |
| Refresh interval | `100` ms |
| Label font | `("Courier", 14, "bold")` |
| Background / pen | Default white background, black ink |

The program does not set any colour: the classic black-on-white look is
the turtle default. A colour version is easy to add, see below.

## ⚙️ Customization Ideas

You can personalize the clock by editing a few values.

-   **Dial size:** change `createClock(160)` in `start()`.
-   **Hand lengths:** change `150`, `125` and `85` in the three
    `createHand()` calls.
-   **Refresh speed:** change `100` in `turtle.ontimer(..., 100)`; use
    `1000` to update once per second.
-   **Colours:** add `turtle.bgcolor("black")` and
    `turtle.pencolor("white")` at the beginning of `start()`.
-   **Font of the labels:** replace `"Courier"` by `"SimHei"` or
    `"Microsoft YaHei"` if your system does not display the Chinese
    characters.
-   **Language of the weekday:** replace the list in `getWeekday()` by
    `['Monday', ...]`.
-   **Date format:** edit the string inside `getDate()`.
-   **Window size:** add `turtle.setup(700, 700)` before `mode('logo')`.

Try a dark background with a white clock: it looks like a real wall clock
at night.

## 💡 What You Can Learn

This project is useful for practising:

1.  The `datetime` module: `today()`, `weekday()`, `microsecond`.
2.  Converting a time into angles with simple arithmetic.
3.  The `turtle.mode('logo')` coordinate system.
4.  Creating custom shapes with `begin_poly()`, `end_poly()` and
    `register_shape()`.
5.  Resizing a shape with `shapesize()`.
6.  Animating without a loop: `turtle.ontimer()`.
7.  Controlling redraw with `tracer(False)` / `tracer(True)`.
8.  Writing text with `write()` and anchoring it with `align='center'`.
9.  Organizing a program into small functions with parameters.
10. Understanding the `if __name__ == "__main__":` entry point.

## 🛠️ Troubleshooting

**The Chinese text appears as boxes or question marks**

-   The `Courier` font does not contain Chinese characters on every
    system.
-   Use `("SimHei", 14, "bold")` or `"Microsoft YaHei"` instead, or
    switch the weekday list to English names.

**The hands do not move**

-   Check that `turtle.mainloop()` is called at the end of `start()`.
-   Check that the `ontimer()` call at the end of `startTick()` is still
    there: without it the clock stops after one tick.

**The window flashes or the text is doubled**

-   Keep `turtle.tracer(False)` before the `printer.write(...)` lines and
    `turtle.tracer(True)` after them.

**The hands point in the wrong direction**

-   `turtle.mode('logo')` must be called before the hands are created,
    otherwise 0° points east instead of up.

**The window closes immediately**

-   Run the file from a terminal, not from a notebook, so that the event
    loop keeps the window open.

**The `python` command is not recognized**

-   Try `python3 python_clock.py`.
-   Check that Python is installed and added to your system `PATH`.

**The dial is not centred**

-   `createClock()` starts with `turtle.reset()`; make sure the default
    turtle has not been moved before the call.

## 🎯 Project Purpose

The purpose of this project is to show how a few lines of Python can turn
a static drawing into a live object. It is a good exercise for beginners
who already know how to draw with turtle and want to go further:
reading the system time, converting it into angles, animating with
timers, and building custom turtle shapes.

------------------------------------------------------------------------

## ❤️ Thank You!

Thank you for exploring **Python Clock -- Python Turtle Graphics**!

Keep coding, keep learning, and keep track of time.

<p align="center">
<strong>Made with Python 🐍 and Turtle Graphics 🐢</strong>
</p>
#（注：内容由AI生成）
