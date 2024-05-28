<a name="readme-top"></a>

# 

![p](https://github.com/bell-kevin/cs2130summer2024markHusonHomework8/blob/main/recursion.PNG)

05 - Homework - Recursion

Due: Wed May 29, 2024 11:59pm

Due: Wed May 29, 2024 11:59pm

ungraded

Attempt

In Progress

NEXT UP: Submit Assignment

Unlimited Attempts Allowed

There are many problems that have a recursive component to them.  In addition, most things that are done recursively can also be done with recursion.   This homework is not concerned with specific recursive problems as it is with simply writing recursive functions.

Recursion

A recursive function/method is one that "calls itself."  From the perspective of a programming language, this means new parameters and local variables are created for the new call to the function, and the function behaves as if it is the only call to the function.  Each call to a function adds a "frame" of data to the stack area of memory.  This memory contains a return address, the address of the previous "frame" on the stack, and all the parameters and local variables.  One key thing about the stack is that is grows "down" in memory, that is things put on the stack are at lower addresses in memory.

![p](https://github.com/bell-kevin/cs2130summer2024markHusonHomework8/blob/main/stackPointer.PNG)

Because each call produces a new stack "frame" the memory locations for parameters and variables are different for each call, allowing us to have a function call itself without overwriting needed memory information.

The two parts of recursion:

Basis:  when do we stop?? 

For most recursive functions and methods we view the basis as the stopping point.  From a more general perspective, the basis is the start from which the solution is built.  Also called the "base case", the basis is the part of the input to the recursion for which no recursive call is needed.  For example, the Fibonacci sequence is recursively defined as follows:

Basis:   Fibonacci(1) = 1,   Fibonacci(2) = 1

When we are trying to find the first or second Fibonacci number we do not make a recursive call.

NOTE:  Sometimes we define the basis as:  F(0) = 0 and F(1)=1, though the value at zero is not really defined.  Numerically we get the same answers for all input values greater than 1.
The "recursive step":

The recursive step or part tells us how to build new values.  Each recursive value is determined using one or more values that have been previously determined.  With Fibonacci, the values for Fibonacci(1) and Fibonacci(2) are already determined by the basis., so we don't need a formula to tell us how to find them.  All the other values are given by the formula:

Fibonacci(n) = Fibonacci(n-1) + Fibonacci(n-2)          for integer n > 2

This is the definition of recursion, in that the value of our function for some given inputs depends on the value of the function for "previous" inputs.
Our first recursive function

First, let's write a function to sum all the integers in the range between two integers.

Algorithm design:  We need a function that will take two parameters and return an integer.  So we will have a header that looks something like:

int sumRange(int val1, int val2)

Our basis will be that if the range only has one number, the value is that number.  If the two numbers are equal then our range contains only one value.  We will never have a sum of zero, unless zero is the only value in the range.  As a result, if the parameters are equal, we will return the value of one of the parameters (I chose the first one, but they're equal so it doesn't matter).

if ((val1 == val2) return val1;

Next, what happens if our numbers are not in the correct order...  If we _assume_ values are in one order and they are in the opposite order that would not work.  So we will correct parameters provided so they are in the order we want.  We can choose the first number as smaller or larger with only minor changes to our algorithm.  Here I will swap the values.

if (val1 < val2) { 
    tempInt = val1;
    val1 = val2;
    val2 = tempInt;
}

For my example code I will choose the first number as the larger number.  This is where our recursive call begins.  We add parameter 1 to the sum of the remaining values in the range.  Our code could look something like:

return val1 + sumRange( val1-1, val2);

That's pretty much it.  When val1 == val2 our recursion will end, otherwise we compute the sum of the range between val1 - 1 and val2.  Because we subtract one each time they will eventually be equal.

Implement the summation function/method and in your main function allow someone to enter a range of values as two integers to test the function.  Here is some sample output (the main program name is recursive):

$./recursive

Please enter your range of integers (on one or more lines)

10

11

The sum of all the integers from 10 to 11 is 21

$./recursive

Please enter your range of integers (on one or more lines)

5 5

The sum of all the integers from 5 to 5 is 5

$./recursive

Please enter your range of integers (on one or more lines)

-1 1

The sum of all the integers from -1 to 1 is 0

$./recursive

Please enter your range of integers (on one or more lines)

100 0

The sum of all the integers from 100 to 0 is 5050

Recursion to print out a string in reverse

Now let's get some practice dealing with strings of characters.  For this next part we will ask the user to enter a string of characters and then print out the reverse of that string... To do this we need to remember that a string is essentially an array of characters. 

Our basis is: If the string has zero characters, print nothing

Recursion:  Print the string after the given letter, then print the given letter

Our process is:

- Ask for the string

- Read in the string (use a function that reads an entire line of input, NOTE you may need to remove a newline character)

- Call printRevString with the string and the a character counter starting at zero

To read a complete line into a string:

C
    



Links to an external site.     - use gets or fgets with stdin as the file from stdio.h
C++
    



Links to an external site.   - use cin.getline in iostream
Java
    



Links to an external site.  - use nextLine() in the standard Scanner

You will need to watch the input buffer.  Since we read in an integer, the input contains the newline... The newline must be removed to read in a string.  In my C++ code I use the cin.ignore function to ignore input up through a newline character.  In C you can use the statement:    while(getc() != '\n');  NOTE this will read until a newline character is found, clearing the input.  This is a link to a Java example for clearing scanner input to allow a string to be entered.
Links to an external site.  Depending on the version you are using Java may use another technique, andhere is a link to another example Links to an external site..  For more information on the Java Scanner see the Oracle Java 11 Scanner documentation.

Links to an external site.

Regardless, for all three languages, the newline character MAY BE included at the end of the string.  Change the character at the length of the string - 1 to a NULL to remove the newline character.  Definitely needed for C, probably not for C++ (it isn't using gcc), unknown for Java.

C     - theString[strlen(thestring) - 1] = '\0';   // requires #include <string.h>
C++   - theString.pop_back();    // There are other options, this is recommended
Java  - theString = theString.substring(0, theString.length()-1);  // not NULL safe

You should also be able to treat the string as an array regardless of which language you are using.
A description of printRevString:

If the character at the counter is not NULL (equal to zero)

          call printRevString with the string a counter + 1

          print the character at the position equal to counter

Our method header would be:

void printRevString(string theString, int position)

To check the character, we can use the same notation as we would with an array:

if (theString[position] != '\0')

NOTE:  we can also use integer values with characters, as they are 8-bit unsigned integer values.

Here is some more sample output:

$./recursion

Please enter your range of integers (on one or more lines)

3 6

The sum of all the integers from 3 to 6 is 18

Please enter a string: Able was I ere I saw Elba.

The reverse of your input is:

.ablE was I ere I saw elbA

./recursion

Please enter your range of integers (on one or more lines)

20 30

The sum of all the integers from 20 to 30 is 275

Please enter a string: Twizzle, Twazzle, Twahzle, Twone, time for this one to come home - Mr. Wizard

The reverse of your input is:

draziW .rM - emoh emoc ot eno siht rof emit ,enowT ,elzhawT ,elzzawT ,elzziwT

 

When you are finished, please submit your code on Canvas.

Choose a submission type

Drag a file here, or click to select a file to uploadDrag a file here, orChoose a file to uploadFile permitted: C, JAVA, CPP, PY

--------------------------------------------------------------------------------------------------------------------------
== We're Using GitHub Under Protest ==

This project is currently hosted on GitHub.  This is not ideal; GitHub is a
proprietary, trade-secret system that is not Free and Open Souce Software
(FOSS).  We are deeply concerned about using a proprietary system like GitHub
to develop our FOSS project. I have a [website](https://bellKevin.me) where the
project contributors are actively discussing how we can move away from GitHub
in the long term.  We urge you to read about the [Give up GitHub](https://GiveUpGitHub.org) campaign 
from [the Software Freedom Conservancy](https://sfconservancy.org) to understand some of the reasons why GitHub is not 
a good place to host FOSS projects.

If you are a contributor who personally has already quit using GitHub, please
email me at **bellKevin@pm.me** for how to send us contributions without
using GitHub directly.

Any use of this project's code by GitHub Copilot, past or present, is done
without our permission.  We do not consent to GitHub's use of this project's
code in Copilot.

![Logo of the GiveUpGitHub campaign](https://sfconservancy.org/img/GiveUpGitHub.png)

<p align="right">(<a href="#readme-top">back to top</a>)</p>
