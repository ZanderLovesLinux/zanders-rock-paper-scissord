4/1:

everything is amazing. I have a free period in art, it's 80 degrees with a breeze, I'm sitting outside, and I have an hour all to myself. I'm just gonna whip this up real quick, and I won't use any internet help that isn't about formatting or something.



update: My goal was to do this without help, but I think something is wrong with random. First, I got an impossible error message. It was a simple if else, there were a few elifs for custom choices between 1 and 3. so to get the gist, x = random.randint(1,3) and then an elif for each number 1-3. I added an else for fun that said "If you're seeing this, someething has gone wrong." AND I SAW IT. WHAT COULD HAVE POSSIBLY HAPPENED???



update1.5: random.randint(1,3) ALWAYS returns 3. I tested it 10 times. The odds of this happening normally are hold on wait a minute have i formatted this wrong



update2: what the future employers looking at my GitHub history

&#x20;   \~\~\~\~\~\~^^

&#x20; File "C:\\Users\\AlexanderGritz\\Downloads\\My projects\\rock, paper, scissors\\rockpaperscissors.py", line 43, in cpucho

&#x20;   cpucho()

&#x20;   \~\~\~\~\~\~^^

&#x20; \[Previous line repeated 992 more times]

&#x20; File "C:\\Users\\AlexanderGritz\\Downloads\\My projects\\rock, paper, scissors\\rockpaperscissors.py", line 35, in cpucho

&#x20;   choice = random.randint(1,2)

&#x20; File "C:\\Program Files\\WindowsApps\\PythonSoftwareFoundation.Python.3.13\_3.13.3312.0\_x64\_\_qbz5n2kfra8p0\\Lib\\random.py", line 340, in randint

&#x20;   return self.randrange(a, b+1)

&#x20;          \~\~\~\~\~\~\~\~\~\~\~\~\~\~^^^^^^^^

&#x20; File "C:\\Program Files\\WindowsApps\\PythonSoftwareFoundation.Python.3.13\_3.13.3312.0\_x64\_\_qbz5n2kfra8p0\\Lib\\random.py", line 322, in randrange

&#x20;   return istart + self.\_randbelow(width)

&#x20;                   \~\~\~\~\~\~\~\~\~\~\~\~\~\~\~^^^^^^^

RecursionError: maximum recursion depth exceeded



NONE OF THIS IS IN MY CODE. I JUST CHANGED random.randint(1,3) TO random.randint(1,2). Am I so bad that i broke python?



Update3: I did not format this wrong. I ran a loop where it printed the result of random.randint(1,3), 5 lines of code.



def testing():

&#x20;   x = random.randint(1,3)

&#x20;   print(x)

&#x20;   testing()

testing()



IT ONLY RETURNED VALUES 1-3. WHAT IS GOING ON?????? I didn't format it wrong as evidenced by that working and also by the python website. I gotta debug.



UPDATE4: IM GOING INSANE IM GOING INSANE

ITS SCHRODINGERS CAT

OK OK SO I THOUGHT IT WAS SOMETHING ABOUT THE CODE SO IN THE ELSE WHERE IT WASN'T 1-3 I ADDED A THING THAT PRINTED WHAT THE VALUE RETURNED AND IT WORKS NOW. WHY DOES IT WORK????? **WHY DOES IT WORK?????????**



If it works don't touch it ig

