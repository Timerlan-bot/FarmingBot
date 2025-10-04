import minescript as ms
from minescript import *
import time
import random
from pynput.mouse import Button, Controller

mouse = Controller()
        
def moveLeft(z, tolerance=random.uniform(0.3, 0.4)):
    
    player_press_left(pressed=True)
    time.sleep(random.uniform(0.3, 0.45))
    mouse.press(Button.left)
    reached = False

    while not reached:
        player = ms.player()
        curent_pos = player.position
        pz = curent_pos[2]

       
        fz = abs(abs(z) - abs(pz))

        if fz <= tolerance:
                    player_press_left(pressed=False)
                    mouse.release(Button.left)
                    reached = True

                    time.sleep(random.uniform(0.1, 0.129))
                    break
        time.sleep(0.004) 




def moveBackward(x, tolerance=random.uniform(0.4, 0.45)):
    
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





def moveRight(z, tolerance=random.uniform(0.4, 0.45)):
    
    player_press_right(pressed=True)
    time.sleep(random.uniform(0.3, 0.45))
    mouse.press(Button.left)
    reached = False

    while not reached:
        player = ms.player()
        curent_pos = player.position
        pz = curent_pos[2]

       
        fz = abs(abs(z) - abs(pz))

        if  fz <= tolerance:
                    player_press_right(pressed=False)
                    reached = True
                    mouse.release(Button.left)
                    
                    break
        time.sleep(0.0001) 




def main():
        moveLeft(-142.7)
        moveBackward(31.550)
        moveRight(-49.33)
        moveBackward(22.440)
        moveLeft(-142.5) 
        moveBackward(13.440)
        moveRight(-49.500)
        moveBackward(4.4)
        moveLeft(-142.35)
        moveBackward(-4.5)
        moveRight(-49.33)
        moveBackward(-13.7)
        moveLeft(-142.35)
        moveBackward(-22.7)
        moveRight(-49.33)
        moveBackward(-31.7)
        moveLeft(-142.35)
        moveBackward(-40.7)
        moveRight(-49.33)


if __name__ == "__main__":
    main()














    