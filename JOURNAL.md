---

title: "Gemote"
author: "Mohammad Sarfaraz"
description: "Its a hand gesture remote which can control mouse pointers, clicks and srcoll edit"
created_at: "20-09-2026"

---

# September 20: Initial Journal/The Idea

Few months ago, My good friend [Ilham_Farooque](https://www.instagram.com/ilham_farooque/) got an idea to build a gyroscope based controller built in a handheld casing which would control the mouse pointer and clicks. 

So, he consulted me about his idea and we decided to work on it together after we were supposed to be done with our ongoing project. I remember I was making CYPRUS the split keyboard and he was working on some website for a CAFÉ.

Days passed then months and we litteraly never talked about it again except for posting few instagram stories. 

Coming back to the last night, I was thinking about some project ideas and I thought to myself I should try make something different this time, something where I can interact with physical world, something where I could put my knowledge of kinemetics and mechanics that I have learnt in highschool.

Then, BOOOOM — What better could be than making a hand gesture controlled car(Coming soon and its gonna be fire🔥🔥)!!
I decided to put the remote in gloves to get that expensive RC car vibe.

![alt text](JOURNAL_ASSETS/journal1_image1.png)

I have always wanted to get one of these!!! Never thought I would get to build it!!


Anyway, this project is a basic version of the remote I am going to be using in my RC car. Essentially its the combination of my design and his idea. The glove would monitor the hand gesture of the user and control the pointers and clicks on the monitor. 

**Total time spent: 0.4 hours**

# September 21: BOM and Workflow

I thought and thought and I thought more and so far I have come up with these features for my 'Gemote'.


* MPU-6050 — for monitoring rotational vector which would also be useful if I wanted to use this feature in my RC car remote.

![alt text](JOURNAL_ASSETS/journal2_image1.png)


* Flex Sensor — This is something I didnt know existed before I used Claude for parts requirement and I am glad I did. Basically its a device which changes its resistance depening on how much it is bent/flexed. So, I can use it on my fingers and palm to control stuffs like left click / right click. Or even I can use it to change modes without using any sort of push button.

![alt text](JOURNAL_ASSETS/journal2_image2.png)

* FSR fingertip pad — It is something that you wear at your finger tips and it detects the pressure applied on or by finger tips. Its mostly used in medical prosthetics which makes it even cooler!! SO, my plan is to use it so that I can register some input by pressing a finger by another. 

![alt text](JOURNAL_ASSETS/journal2_image3.png)

* Coin vibration motor — You can already guess by the name - its a small dc motor which I would use for feedback mechanism.

![alt text](JOURNAL_ASSETS/journal2_image4.png)

* Micro Controller — This is one the most crucial part of the design and I need to do it right. For now, I am choosing a board with good bluetooth capability since its a mouse. I am choosing Seeed XIAO nRF52840 instead of some Esp32 board because  
  One: It far excels in bluetooth capabilities than any Esp32 varient.  
  and Two: Its Seed Xiao so size wouldnt be an issue.   
The only issue is lower number of pins and I am likely going to need to use two of these boards, but we will see when we actually get to the build part. Maybe the cad would help me decide. 

![alt text](JOURNAL_ASSETS/journal2_image5.png)

* Power — Honestly I have yet not decided what to use to power the device. I guess I will decide it after I am done with the setup and coding. While its also high likely I will be using some sort of Rechargable Li-po battery.

* Others — Ofc gloves, fabrics, anything glvoes related and what not.

Also I wanted to say that I might change some components based on requirement.

---

Okay, now lets talk about how I am actually going to pull these off — **I DONT KN0W!!!!**     
First, I am gonna spend a week getting basics of C++ so that I can actually understand the moudues/libs that I am going to be using in firmware.   
Then I will start working on circuit part, I will make the schematics and if necessary a PCB. Then I will start coding the device which is actually the hardest yet the best part of the project.  
And then I will do some cad work for the body where all electronics will fit in and lastly I will put everything together on glove.  

Also, The workflow could change depending on what I feel like, so I guess you could say there is no workflow 😭😭. 

---

**Total time spent: 3.2 hours**

# October 7: Got the board's symbol..

I know, I know, its been more than 15 days since I wrote my last journal and its a bit relieving that I am finally getting back to it. Its really frustrating when you are in the middle of a project and life shit happens. Specially for me, I have my finals coming up, the college applications, the continuous thought of the future and of the life.  
And it scares me. It scares me to the extent that I had my first ever anxiety attack last week. 

Thanks to my friend I was able to get my shit together. 

Okay! that aside, I managed to put some work into the schematics. And as mentioned in my previous devlog I am going to be using [SEEED XIAO nRF52840 Sense PLUS](https://wiki.seeedstudio.com/XIAO_BLE/) as the micro controller. I chose this specific variant because I get just enough number of pins to work with and ofc more reasons I have stated in my previous devlog. 

Now, coming back to schematic part — 

I had hard time finding the kicad_symbol for the mcu. I mean I looked it up on [https://wiki.seeedstudio.com/XIAO_BLE/](https://wiki.seeedstudio.com/XIAO_BLE/), and it did have a link for design footprints and symbols. 

![alt text](JOURNAL_ASSETS/journal3_image3.png)

I added it in my kicad symbol library but for some reason it wouldn't appear in the symbol list.

So, I tried a different approach. I first downloaded the kicad project file from the website.

![alt text](JOURNAL_ASSETS/journal3_image4.png)

Then, opened the project in my kicad and exported the symbol of mcu using edit in symbol editor property.

![alt text](JOURNAL_ASSETS/journal3_image6.png)

\*sigh!!* 😭😭

After frying my brain for more than an hour I finally got it in the symbol list, then did some labelling. 

![alt text](JOURNAL_ASSETS/journal3_image5.png)

**Total time spent: 3.8 hours**

----

# October 10: Schematics complete!

Before I moved on to the other parts of the schematic, I wanted to have a basic idea about the board's battery compatibility. Although I knew that most SEEED XIAO Series have somewhat similar battery charging and protection circuitry, it was then that I realised there might be something wrong with my schematic symbol. 

So, basically, the board uses pin P0.14 and P0.31 for battery voltage monitoring with the ADC on P0.31.

![alt text](JOURNAL_ASSETS/journal4_image3.png)

I was a little confused by the fact that I had a breakout pin P0.31 on my board symbol but, in the documentation it says you can read the battery voltage from P0.31. 

And **BOY!!** My intuition was right.   
When I looked more closely at the schematics I realised that the wiring looked a little bit similar to how we read analog values from sensors(e.g., Photoresistor). 

![alt text](JOURNAL_ASSETS/journal4_image4.png)

*So why make the breakout pin if you already got the pin in use??* — **"I DONT KNOW"**


So, do I need to change my symbol??   
Well, I first thought of designing the symbol myself, and I even got started with the symbol design. But I thought I should compare my symbol with the breakout board on the official website one last time. 

![alt text](JOURNAL_ASSETS/journal4_image5.png)

![alt text](JOURNAL_ASSETS/journal4_image6.png)

And honestly, there weren't any major differences, just some extra pins and that was a relief. Then, I used a variable resistor symbol for flex sensors because essentially it is a resistor which changes its resistance based on how much its bent. Then, I wired and also used a 10k resistor as voltage divider which I might change the value of if necessary.

![alt text](JOURNAL_ASSETS/journal4_image1.png)

Next, I started working on the feedback part and I decided to go with mofset setup to control the ON/OFF and the frequency of the vibration of motor(PWM) by connecting the base of mofset with a PWM pin. I also learnt that you need to have a diode connected in parallel between the two pins of motor because when you turn off the current the coil of motor generates an induced voltage due to sudden change in current. 

![alt text](JOURNAL_ASSETS/journal4_image2.png)

The direction of the induced current depends on the current before the sudden change(i.e. decrease) as it tries to resists the change in magnetic flux. So, the diode in parallel makes a one way circuit for the induced current to flow and reenter the coil of motor(same direction) and that is the reason why motors stops gradually as the induced current decreases gradually.


Finally, I completed the rest of schematics which was pretty intuitive.

![alt text](Schematic/GEMOTE.svg)

Now time for coding!! — **I guess**. Also, I hope I dont come back to schematic again😭.

**Total time spent: 4.3 hours**

-----

# October 28: Coding day

Last week I thought I should start working on the code part for my project and I did some research on the workflow.  
And learnt that there are two ways that I could control mouse pointer using my sensor — 

* We code the firmware directly without needing external software on the device, which is how most mouse / keyboard works. 
* We use an external software / python script to work alongside the hardware / sensor data for the operation on the device(i.e. mouse input).

And I decided that I would go for the latter for development as it would be easier to debug logic part in python and I woudlnt have to worry much about memory and stuff. And once I have everything working to my satisfaction, I would try put everything(i.e. firmware) on the hardware. 

I sat down and opened the GEMOTE folder in Vscode but, I didnt know what to do as I had never worked with an IMU or flex sensor before. I did checked for parts on [tinkercad](https://tinkercad.com) and [wokwi](https://wokwi.com) in hopes that I would be able to code my project without having an actual hardware irl.  But, soon did I realized that the sensors in wokwi or tinkercad are unrealistically tuned for real world. 

So, I used one of my 10$ hardware grant to buy a 6-axis IMU and a flex sensor. I wanted to get a 9 axis IMU but I couldn't afford that so I got the closest IMU I could get. 

Then, I wired everything up — 

![alt text](JOURNAL_ASSETS/journal5_image1.jpg)

Components used above:

1. [SEEED XIAO ESP32 S3](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/)
2. [LSM6DSO 6-axis IMU](https://robocraze.com/products/smartelex-lsm6dso-6-dof-accelerometer-and-gyroscope-sensor-breakout)
3. [Flex sensor 2.2 inches](https://robocraze.com/products/flex-sensor-2-2)

Then, I went on coding and spend more than 3 hours figuring out why my serial monitor wasnt working 😭😭. 
I still dont know what was the problem, but it works now and that is all I want. Then I wrote a python script to control the clicks using flex sensor which was **pretty fucking cool!!!!!!!**.

**Total time spent: 4.8 hours**


# November 25: Calibration

And again, after my usual one month of disappearance, I appear before you guys to share the update on the project. 

Before I started working on the firmware, I thought, I needed to have a basic understanding of how IMU actually works. And I found this really cool playlist on youtube which I really advise anyone who starts to work on an IMU to watch —

https://youtube.com/playlist?list=PLGs0VKk2DiYwEo-k0mjIkWXlkrJWAU4L9&si=Zked7d6ZhOzNWwoj

While watching videos, I learnt that there is a thing called calibration which is necessary in almost all engineering work which includes sensors and instruments. I would try to explain calibration as "It is the process of comparing an instrument’s readings (with their uncertainty) against a known reference (a standard) to find how its output relates to the true value, and then correcting for or documenting the difference".

So I planned to learn the method of calibration for my sensor and in doing so I decided to write about it which I will be posting on my website: https://blog.ayysappling.com

Initially, I used a per axis method to calibrate the value of each axis(x, y and z) and I used this equation t

<div align="center">

## $R = st+ b$

</div>

$R$(Raw value): Raw value from sensor  
$s$(Scale): Scale at which the value deflects. If you compare the above equation with **y = mx+c** then m would be the scale/slope at which y deflects  
$t$(True value): It is the calibrated value that we put the use.  
$b$(Bias): It is the zero error in the sensor.  

As you can see, we have three unknown in the equation $s$ and $b$ to find $t$, so logically we need two different equations. Therefore, I used two reference value of $t$ - 1 and -1 and I got:

<div align="center">

## $b = \frac{raw_{\text{up}} - raw_{\text{down}}}{2}$

## $s = \frac{raw_{\text{up}} + raw_{\text{down}}}{2}$

</div>

Then I learnt that there is a better way to calibrate the values of accelerometer than applying per axis method to each axis. I had to use a 3x3 matrix M in a way that the three columns represents orientation w.r.t x_axis, y_axis and z_axis when there true values were 1 and -1 and rows reflects $s$ in form of **[x, y, z]** axes at those orientation. Something like this:

![alt text](./JOURNAL_ASSETS/journal6_image1.png)

and the equation looks like this: 

<div align="center">

## $R = Mt+ b$
## $t = M^{\text{-1}}.(raw - b)$

</div>

Initially, when I was calculating the $t$, instead of the formula above, I used this formula $t = (raw-b)M^{\text(-1)}$, but soon after putting it in a python script I realized that "its crap", I wasn't getting the value I expected. My reasoning behind using that formula was — since, $raw - b$ was a 1x3 matrix and $M^{\text{-1}}$ a 3x3, there is only one way their multiplication is defined, which is: $(raw - b)_{\text{1x3}}.M_{\text{3x3}}^{\text{-1}}$ . So to achieve that, I took the transpose of $(raw-b)$ then used it in 
$t = M^{\text{-1}}.(raw - b)$.

For comparison, look at these outputs, when True value of three axes is: [x, y, z] = [0, 0, 1] -

$t = (raw - b).M^{\text{-1}}$:  

```
0.019,-0.064,0.999
0.018,-0.066,0.997
0.016,-0.067,1.0
0.018,-0.068,1.0
0.019,-0.067,0.998
```
$t = M^{\text{-1}}.(raw - b)$:

```
0.0,-0.003,1.002
-0.001,-0.005,1.0
-0.003,-0.006,1.003
-0.001,-0.006,1.003
0.0,-0.006,1.001
```

**Calculating bias**:

Calculated Bias is in form of a matrix as: **[bias_x[0], bias_y[1], bias_z[2]]**, where bias_x, bias_y and bias_z is the same bias as in per axis method for axis x, y and z respectively. 

**Total time spent: 6.5 hours**

# November 27: Started working on enclosure. 

It was finally the time that I started working on the aesthetic of my project. To be honest I was avoiding this part for quite a while, at some point I even convinced myself - "yo, fuck the enclosure, it aint even necessary". But, it is necessary if you want your project to look good.

First, I needed to find some designs so I went on a 'gadget hunt' on pinterest. I scrolled and scrolled and scrolled more
and I found some really cool designs. Then came the hard part, decide what to take from which design, and, after a few more hours of absolutely frying my brain and pooping all over my notebook with my shitty drawings, I finally came up with something which remotely looked like a design. 

<img src="./JOURNAL_ASSETS/journal7_image1.jpeg" alt="Alt text" width="300">
<img src="./JOURNAL_ASSETS/journal7_image2.jpeg" alt="Alt text" width="300">

Then I looked up the measurements of **SEEED XIAO nRF52840 Sense Plus**, wrote it down; again, took some measurements and then started the project in fusion 360. 

Drew the sketch:

<img src="./JOURNAL_ASSETS/journal7_image3.png" alt="Alt text" width="500">

Extruded it to the height of 15 cm:

<img src="./JOURNAL_ASSETS/journal7_image4.png" alt="Alt text" width="500">

After adding few chamfers , I came up with two model:

<img src="./JOURNAL_ASSETS/journal7_image5.png" alt="Alt text">
<img src="./JOURNAL_ASSETS/journal7_image6.png" alt="Alt text">

I went with the first one, then I shelled the case and added the section wall for mcu board:

<img src="./JOURNAL_ASSETS/journal7_image7.png" alt="Alt text">
<img src="./JOURNAL_ASSETS/journal7_image8.png" alt="Alt text">

I made the part of the back lower for the wires to pass through, and then I made a cutout for usb usb port and split the body into top and bottom:

<img src="./JOURNAL_ASSETS/journal7_image9.png" alt="Alt text">

Then, I started working on the joint mechanism, first, I used claude to research on screw sizing, their mount method and screw boss positions and structure. Eventually I decided to go with heat set insert method as those are cleanest and most durable and I chose M2 screws for my casing is small and I don't have much space left. 

This is a structure and its measurement:

<img src="./JOURNAL_ASSETS/journal7_image10.png" alt="Alt text">

Then,

<img src="./JOURNAL_ASSETS/journal7_image11.png" alt="Alt text">
<img src="./JOURNAL_ASSETS/journal7_image12.png" alt="Alt text">

And repeated the process with top part. 

**Total time spent: 6.2 hours**


# December 6: Final look (design)

After I was done with the interior and almost 95 percent of structural part, I went on and added details some for aesthetic and some for efficiency. 

As SEEED XIAO nRF52840 Sense Plus don't have mounting holes, I had to find another way to secure my board in its place. So, I decided to add a physical restrain above it, something like this:

<img src="./JOURNAL_ASSETS/journal8_image1.png" alt="Alt text">
<img src="./JOURNAL_ASSETS/journal8_image2.png" alt="Alt text">

If you noticed, I have left quite a lot of space above the board and you can see why. 

Then, I scrolled through pinterest for  more than 2 hours and spent about 6 hours figuring the exteriors for my case, lastly I decided to add this:

<img src="./JOURNAL_ASSETS/journal8_image3.png" alt="Alt text">

<img src="./JOURNAL_ASSETS/journal8_image4.png" alt="Alt text">

<img src="./JOURNAL_ASSETS/journal8_image5.png" alt="Alt text">


Then, I added a cutout for wires to passthrough, and after adding few more details, it was ready for renders. 

<img src="./JOURNAL_ASSETS/journal8_image6.png" alt="Alt text">


**Renders**:

<img src="./JOURNAL_ASSETS/R_1.png" alt="Alt text">

<img src="./JOURNAL_ASSETS/R_2.png" alt="Alt text">

<img src="./JOURNAL_ASSETS/R_3.png" alt="Alt text">

<img src="./JOURNAL_ASSETS/R_5.png" alt="Alt text">



Overall, I was quite happy with the result.

Banner:

<img src="./JOURNAL_ASSETS//B_2.png" alt="Alt text">


**Time spent: 4.2 hours**