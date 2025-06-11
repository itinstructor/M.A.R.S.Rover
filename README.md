# M.A.R.S. Rover

The 4tronix MARS Rover is loosely based on the Curiosity and other Mars 2020 rovers from NASA. It uses the same rocker arm, bogey, and differential arm mechanisms.

- I purchased the Raspberry Pi Zero version of the MARS Rover.
- The onboard battery pack can power a Pi Zero W. I tried a Pi Zero 2 W, it would not run on the battery pack.
- I went with Bookworm Lite for the OS, no GUI, only a CLI.
- https://shop.4tronix.co.uk/products/marsrover 

<img src="https://cdn.shopify.com/s/files/1/0271/0223/products/IMG_0019a_1024x1024.jpg?v=1574265067" alt="4tronix Mars Rover" width="400"/>

## Code

- web_stream_picamera2.py (Low overhead web streaming)


## 4tronix Rover Libraries

- rover.py: Rover library from 4tronix - must be in the program folder
- pca9685.py: Rover library from 4tronix - must be in the program folder

## Changes

- 06-11-2025: Modified code from the picamera2 library to create a streaming web server.
 
## Purpose

I am an Information Technology Instructor at Western Nebraska Community College. I teach Information Technology, CyberSecurity and Computer Science.
Who can ever have enough robots? Who doesn't want to drive their own MARS Rover?

This repository is for my personal projects with the M.A.R.S. Rover.

- Facebook: [Facebook WNCC IT Program](https://www.facebook.com/wnccitprogram/)
- YouTube: [YouTube WINCC IT Program](https://www.youtube.com/@williamloringitinstructor)

### License

<a rel="license" href="http://creativecommons.org/licenses/by-nc-sa/4.0/"><img alt="Creative Commons License" style="border-width:0" src="https://i.creativecommons.org/l/by-nc-sa/4.0/88x31.png" /></a><br />This work is licensed under a <a rel="license" href="http://creativecommons.org/licenses/by-nc-sa/4.0/">Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License</a>.

Copyright (c) 2024-25 William A Loring
