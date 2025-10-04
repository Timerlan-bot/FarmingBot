import minescript as ms
from minescript import *
import time
import random
from pynput.mouse import Button, Controller

mouse = Controller()
        
def moveLeft(z, tolerance=random.uniform(0.3, 0.45)):
    
    player_press_left(pressed=True)
    time.sleep(random.uniform(0.3, 0.45))
    mouse.press(Button.left)
    reached = False

    while not reached:
        player = ms.player()
        curent_pos = player.position
        pz = curent_pos[2]

       
        fz = abs(z - pz)

        if fz <= tolerance:
                    player_press_left(pressed=False)
                    mouse.release(Button.left)
                    reached = True

                    time.sleep(random.uniform(0.1, 0.129))
                    break
        time.sleep(0.004) 




def moveBackward(x, tolerance=random.uniform(0.3, 0.45)):
    
    player_press_backward(pressed=True)

    reached = False

    while not reached:
        player = ms.player()
        curent_pos = player.position
        px = curent_pos[0]

        fx = abs(x - px)
       

        if fx <= tolerance:
                    player_press_backward(pressed=False)
                    reached = True
                    time.sleep(random.uniform(0.1, 0.129))
                    break
        time.sleep(0.0004) 





def moveRight(z, tolerance=random.uniform(0.3, 0.45)):
    
    player_press_right(pressed=True)
    time.sleep(random.uniform(0.3, 0.45))
    mouse.press(Button.left)
    reached = False

    while not reached:
        player = ms.player()
        curent_pos = player.position
        pz = curent_pos[2]

       
        fz = abs(z - pz)

        if  fz <= tolerance:
                    player_press_right(pressed=False)
                    reached = True
                    mouse.release(Button.left)
                    
                    break
        time.sleep(0.001) 




def main():
        if abs(abs(ms.player().position[0]) - 136.45) < 1:
             moveLeft(46.7)
             moveBackward(-127.3)
        if abs(abs(ms.player().position[0]) - 127.3) < 1: 
              moveRight(-142.7)
              moveBackward(-118.3)
        if abs(abs(ms.player().position[0]) - 118.3) < 1: 
              moveLeft(46.7)
              moveBackward(-109.3)
        if abs(abs(ms.player().position[0]) - 109.3) < 1: 
              moveRight(-127.3)
              moveBackward(-100.3)
        if abs(abs(ms.player().position[0]) - 100.3) < 1: 
              moveLeft(46.7)
              moveBackward(-91.3)
        if abs(abs(ms.player().position[0]) - 91.3) < 1: 
              moveRight(-127.3)
              moveBackward(-82.3)
        if abs(abs(ms.player().position[0]) - 82.3) < 1: 
              moveLeft(46.7)
              moveBackward(-73.3)
        if abs(abs(ms.player().position[0]) - 73.3) < 1: 
              moveRight(-127.3)
              moveBackward(-64.3)
        if abs(abs(ms.player().position[0]) - 64.3) < 1: 
              moveLeft(46.7)
              moveBackward(-55.3)
        if abs(abs(ms.player().position[0]) - 55.3) < 1: 
              moveRight(-127.3)
                                                         
        else:
             exit()

if __name__ == "__main__":
    main()
