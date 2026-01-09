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
left_drive = Motor(Ports.PORT6, GearSetting.RATIO_18_1, False)
#Initialize right_drive
right_drive = Motor(Ports.PORT1, GearSetting.RATIO_18_1, True)

#Initialize the arms
left_arm = Motor(Ports.PORT10, GearSetting.RATIO_18_1,True)
right_arm = Motor(Ports.PORT9, GearSetting.RATIO_18_1)

#Initialize drivetrain
drivetrain = DriveTrain(left_drive, right_drive)
drivetrain.set_drive_velocity(100,PERCENT)
drivetrain.set_turn_velocity(100,PERCENT)

#test git

#Initializig the arm movemnets 
arms = DriveTrain(left_arm, right_arm)
arms.set_drive_velocity(50, PERCENT)


armsGroup = MotorGroup(right_arm, left_arm)
driveGroup = MotorGroup(right_drive, left_drive)

TurnRightS = DriveTrain(armsGroup, left_drive)
TurnLeftS = DriveTrain(armsGroup, right_drive)

#Drives both arms and drivetrain
body = DriveTrain(armsGroup, driveGroup)


def go():
    body.set_drive_velocity(50, PERCENT) #Set speed for driving
    body.drive_for(FORWARD, 500, MM) #Drive forward for mm distance 

motor = Motor(Ports.PORT4, GearSetting.RATIO_18_1, True)

def when_started1():
    drivetrain.set_drive_velocity(50, PERCENT) #Set speed for driving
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







 
    '''  drivetrain.drive_for(FORWARD, 43, INCHES)


    drivetrain.drive_for(REVERSE, 6,INCHES)
    drivetrain.turn_for(LEFT, 52.76,DEGREES)
    drivetrain.drive_for(FORWARD, 6,INCHES)
    wait(0.5, SECONDS)
    drivetrain.turn_for(RIGHT, 52.76,DEGREES)
    drivetrain.drive_for(FORWARD, 13,INCHES)
    drivetrain.drive_for(REVERSE, 3 ,INCHES)

    
    arms.drive_for(REVERSE, 20, INCHES)
    wait(1, SECONDS)
 '''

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

#when_started1()
# when_started2()

def beginAutonomous():
    #body turns both the intake and the wheels
    #drivetrain is just the wheels

    body.set_turn_velocity(100, PERCENT) #Set speed for driving
    TurnLeftS.set_turn_velocity(100, PERCENT) #Set speed 
    TurnRightS.set_turn_velocity(100, PERCENT) #Set speed 
    drivetrain.set_turn_velocity(100, PERCENT) #Set speed 

#This paragraph works
    body.turn_for(LEFT, 45, DEGREES) 
    drivetrain.drive_for(FORWARD, 34.5, INCHES)
    TurnLeftS.turn_for(LEFT, 110, DEGREES)
    drivetrain.drive_for(FORWARD, 21, INCHES)
    TurnRightS.turn_for(LEFT, 90, DEGREES)
    #drivetrain.turn_for(RIGHT, 45, DEGREES)
    drivetrain.drive_for(FORWARD, 10, INCHES) 
    body.turn_for(RIGHT, 12, DEGREES)

    drivetrain.drive_for(REVERSE, 15, INCHES)
    drivetrain.turn_for(RIGHT, 135, DEGREES)
    body.turn_for(RIGHT, 20, DEGREES) 
    drivetrain.drive_for(REVERSE, 15, INCHES)
    drivetrain.turn_for(LEFT, 135, DEGREES)
    drivetrain.drive_for(FORWARD, 36, INCHES)
    body.turn_for(FORWARD, 20, DEGREES)

    wait(0.5, SECONDS)

    drivetrain.drive_for(REVERSE, 15, INCHES)
    drivetrain.turn_for(LEFT, 180, DEGREES)
    body.turn_for(LEFT, 20, DEGREES) 
    drivetrain.drive_for(REVERSE, 15, INCHES)
    drivetrain.turn_for(RIGHT, 180, DEGREES)
    body.drive_for(FORWARD, 12, INCHES)

    wait(0.5,SECONDS)

    drivetrain.drive_for(REVERSE, 15, INCHES)
    drivetrain.turn_for(LEFT, 180, DEGREES)
    body.turn_for(LEFT, 20, DEGREES) 
    drivetrain.drive_for(REVERSE, 15, INCHES)
    drivetrain.turn_for(RIGHT, 180, DEGREES)
    body.drive_for(FORWARD, 12, INCHES)

    wait(0.5, SECONDS)

    drivetrain.drive_for(REVERSE, 24, INCHES)
    drivetrain.turn_for(LEFT, 90, DEGREES)
    drivetrain.drive_for(FORWARD, 12, INCHES)
    body.drive_for(LEFT, 20, INCHES)
    drivetrain.drive_for(REVERSE, 12, INCHES)
    drivetrain.turn_for(RIGHT, 90, DEGREES)

#beginAutonomous()
    
#body.drive_for(FORWARD, 20, INCHES)


def testMethod():
     body.set_drive_velocity(100, PERCENT) #Set speed for driving
     
        
#testMethod()
beginAutonomous()