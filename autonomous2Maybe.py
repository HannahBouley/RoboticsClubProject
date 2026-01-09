# ---------------------------------------------------------------------------- #
#                                                                              #
# 	Module:       main.py                                                      #
# 	Author:       hanna                                                        #
# 	Created:      10/31/2023, 3:56:53 PM                                       #
# 	Description:  V5 project                                                   #
#                                                                              #
# ---------------------------------------------------------------------------- #

# Library imports
from vex import *

# Brain should be defined by default
brain=Brain()

brain.screen.print("Hello V5 HII")

#Initialize left_drive
left_drive = Motor(Ports.PORT1, GearSetting.RATIO_18_1, True)
#Initialize right_drive
right_drive = Motor(Ports.PORT9, GearSetting.RATIO_18_1, True)

#Initialize drivetrain
drivetrain = DriveTrain(left_drive, right_drive)

motor = Motor(Ports.PORT4, GearSetting.RATIO_18_1, True)

def when_started1():
    left_drive.set_velocity(50, PERCENT) #Set speed for driving
    right_drive.set_velocity(50, PERCENT) #Set speed for driving

    drivetrain.set_turn_velocity(50, PERCENT) #Set turn speed


    drivetrain.drive_for(FORWARD, 500, MM) #Drive forward for mm distance   
    drivetrain.turn_for(RIGHT, 90, DEGREES) #Turn right for % degrees
    drivetrain.drive_for(FORWARD, 100, MM) #Drive forward for mm distance
   #Put in acorn
    drivetrain.turn_for(RIGHT, 120, DEGREES) #Turn right for % degrees
    drivetrain.drive_for(FORWARD, 500, MM) #Drive forward for mm distance  
   #Pick up acorn
    drivetrain.turn_for(RIGHT, 180, DEGREES) #Turn right for % degrees
    drivetrain.drive_for(FORWARD, 500, MM) #Drive forward for mm distance  
    drivetrain.turn_for(RIGHT, 30, DEGREES) #Turn right for % degrees
    #Put in acorn
    drivetrain.turn_for(LEFT, 160, DEGREES) #Turn left for % degrees
    drivetrain.drive_for(FORWARD, 200, MM) #Drive forward for mm distance
    #Pick up acorn
    drivetrain.turn_for(LEFT, 160, DEGREES) #Turn left for % degrees
    drivetrain.drive_for(FORWARD, 200, MM) #Drive forward for mm distance
    drivetrain.turn_for(LEFT, 30, DEGREES) #Turn left for % degrees
    #Put in acorn


def when_started2():
    drivetrain.set_drive_velocity(50, PERCENT) #Set speed for driving
    drivetrain.set_turn_velocity(50, PERCENT) #Set turn speed

    drivetrain.drive_for(FORWARD, 500, MM) #Drive forward for mm distance   
    drivetrain.turn_for(LEFT, 90, DEGREES) #Turn right for % degrees
    drivetrain.drive_for(FORWARD, 100, MM) #Drive forward for mm distance
   #Put in acorn
    drivetrain.drive_for(REVERSE, 100, MM) #Drive reverse for mm distance
    drivetrain.turn_for(RIGHT, 160, DEGREES) #Turn right for % degrees
    drivetrain.drive_for(FORWARD, 200, MM) #Drive forward for mm distance  
   #Pick up acorn
    drivetrain.turn_for(RIGHT, 60, DEGREES) #Turn right for % degrees
    drivetrain.drive_for(FORWARD, 300, MM) #Drive forward for mm distance  
    #Drop Acorn
    drivetrain.turn_for(LEFT, 90, DEGREES) #Turn right for % degrees
    drivetrain.drive_for(FORWARD, 300, MM) #Drive forward for mm distance 
    #Pick up acorn
    drivetrain.turn_for(RIGHT, 60, DEGREES) #Turn right for % degrees
    drivetrain.drive_for(FORWARD, 300, MM) #Drive forward for mm distance
    #Drop Acorn

def practice():
    motor.set_velocity(50, PERCENT)
    motor.stop
    motor.spin(REVERSE, 2)
   


'''   
    drivetrain.set_drive_velocity(100, PERCENT) #Set speed for driving
    drivetrain.set_turn_velocity(100, PERCENT) #Set turn speed
    drivetrain.drive_for(FORWARD, 500, MM) #Drive forward for mm distance
    drivetrain.turn_for(RIGHT, 90, DEGREES) #Turn right for % degrees
    drivetrain.turn_for(LEFT, 90, DEGREES) #Turn left for % degrees
    drivetrain.drive_for(REVERSE, 500, MM) #Drive reverse for mm distance
  ''' 


# left_drive.spin(DirectionType.FORWARD, 50, VelocityUnits.PERCENT)    #Makes the motor spin
# right_drive.spin(DirectionType.FORWARD, 50, VelocityUnits.PERCENT)   #Makes the motor spin


when_started2()

