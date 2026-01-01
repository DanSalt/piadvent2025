# Imports
from machine import Pin
from neopixel import NeoPixel
import time
import random

# Makes a complete loop a random number of times
def completeLoop(ring, lockedin):

    looptimes = random.randint(1,3)
    
    # Loop between 1 and 3 times
    for l in range(looptimes):
        
        for i in range(12):
            
            # Light in blue
            ring[i] = (0,0,10)
            ring.write()
            time.sleep(0.1)
            
            # If the chevron was already locked in,
            # then return it to the "locked in" colour
            if (i <= lockedin):
                ring[i] = (0,10,0)
            else:
                ring[i] = (0,0,0)
            ring.write()

# Makes a partial loop around to the target chevron
def partialLoopTo(ring, index, lockedin):
    for i in range(index):
        
        # Light in blue
        ring[i] = (0,0,10)
        ring.write()
        time.sleep(0.1)
        # If the chevron was already locked in,
        # then return it to the "locked in" colour
        if (i <= lockedin):
            ring[i] = (0,10,0)
        else:
            ring[i] = (0,0,0)
        ring.write()

# Lock in the chevron, in a dim green
def lockIn(ring, index):

    ring[index] = (0,10,0)
    ring.write()
    

########################################
# Start of the actual program here

# Define the strip pin number (2) and number of LEDs (12)
ring = NeoPixel(Pin(2), 12)

# Turn off all LEDs before program start
ring.fill((0,0,0))
ring.write()
time.sleep(1)

# Start with no chevrons locked in
locked = -1

for i in range(12):

    # Chevron Lock-In
    completeLoop(ring, locked)
    partialLoopTo(ring, i, locked)
    lockIn(ring,i)
    locked = i
    time.sleep(2)
    
# Open the wormhole!
ring.fill((0,0,80))
ring.write()
