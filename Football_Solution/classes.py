import pygame
import os
import random

class Player():
    #private username
    #private HighScore

    def __init__(self, theUsername, theHighScore, theSelectedTeam):
        self.username = theUsername
        self.highScore = theHighScore
        self.selectedTeam = theSelectedTeam

    def setUsername(self, username):
        self.username = username

    def getUsername(self):
        return self.username

    def setHighScore(self, highScore):
        self.highScore = highScore

    def getHighScore(self):
        return self.highScore

    def setSelectedTeam(self, newTeam):
        self.selectedTeam = newTeam

    def getSelectedTeam(self):
        return self.selectedTeam





class PenaltyTaker():
    #private background
    #private totalScore
    #private shotDirection

    def __init__(self, theTotalScore, theShotDirection):
        self.totalScore = theTotalScore
        self.shotDirection = theShotDirection

    # Ball starting position
        self.ballX = 500 # Initial x-coordinate of the ball
        self.ballY = 540 # Initial y-coordinate of the ball

        # Ball destination
        self.targetX = 500 # Initial x-coordinate of the target destination
        self.targetY = 500 # Initial y-coordinate of the target destination

        self.ballMoving = False # Flag to indicate if the ball is moving

        # shooting zones represented as rectangles on the screen
        self.shotZones = {
            "Top Left": pygame.Rect(150, 175, 150, 100),
            "Top Centre": pygame.Rect(450, 175, 100, 100),
            "Top Right": pygame.Rect(750, 175, 100, 100),

            "Middle Left": pygame.Rect(150, 275, 100, 100),
            "Middle Centre": pygame.Rect(450, 250, 100, 100),
            "Middle Right": pygame.Rect(750, 250, 100, 100),

            "Bottom Left": pygame.Rect(150, 350, 100, 100),
            "Bottom Centre": pygame.Rect(450, 350, 100, 100),
            "Bottom Right": pygame.Rect(750, 350, 100, 100)
        }

    def setTotalScore(self, totalScore):
        self.totalScore = totalScore

    def getTotalScore(self):
        return self.totalScore

    def setShotDirection(self, shotDirection):
        self.shotDirection = shotDirection

    def getShotDirection(self):
        return self.shotDirection

    def selectShot(self, mousePosition): #function to select the shot direction based on the mouse position

        for zone, rectangle in self.shotZones.items(): #for every zone and rectangle in the shotZones dictionary, check if the mouse position is within the rectangle

            if rectangle.collidepoint(mousePosition): #if the mouse position is within the rectangle, set the shot direction to the zone and set the target position to the center of the rectangle

                self.shotDirection = zone #set the shot direction to the zone

                self.targetX = rectangle.centerx #set the target position to the center of the rectangle
                self.targetY = rectangle.centery #set the target position to the center of the rectangle

                self.ballMoving = True #set the ball moving flag to True, showing that the ball is moving towards the target position

                return zone #returns the zone that was selected based on the mouse position

        return None #returns None if no zone was selected

    def updateBall(self):

        if self.ballMoving: #if the ball is moving, update its position towards the target position

            speed = 5 #speed at which the ball moves towards the target position

            if self.ballX < self.targetX: #if the ball's x-coordinate is less than the target x-coordinate, move the ball to the right by the speed value, but not exceeding the target x-coordinate
                self.ballX = min(self.ballX + speed, self.targetX)

            elif self.ballX > self.targetX: #if the ball's x-coordinate is greater than the target x-coordinate, move the ball to the left by the speed value, but not going below the target x-coordinate
                self.ballX = max(self.ballX - speed, self.targetX)

            if self.ballY < self.targetY: #if the ball's y-coordinate is less than the target y-coordinate, move the ball down by the speed value, but not exceeding the target y-coordinate
                self.ballY = min(self.ballY + speed, self.targetY)

            elif self.ballY > self.targetY: #if the ball's y-coordinate is greater than the target y-coordinate, move the ball up by the speed value, but not going above the target y-coordinate
                self.ballY = max(self.ballY - speed, self.targetY)

            if self.ballX == self.targetX and self.ballY == self.targetY: #if the ball has reached the target position
                self.ballMoving = False #ball has reached the target position, so set the ball moving flag to False
                return True #tells the main loop that the shot has just finished

        return False

    def resetBall(self): #puts the ball back on the penalty spot
        self.ballX = 500
        self.ballY = 540
        self.ballMoving = False


class Goalkeeper():
    #private background
    #private totalScore
    #private diveDirection

    HOME = (500, 345) #where the gloves are while waiting (change to suit the goal image)
    SPEED = 6 #speed at which the goalkeeper moves

    #which image to use for each zone, and whether to mirror it
    POSES = {
        "Top Left": ("dive_high", False),
        "Top Centre": ("jump", False),
        "Top Right": ("dive_high", True),
        "Middle Left": ("dive_mid", False),
        "Middle Centre": ("catch", False),
        "Middle Right": ("dive_mid", True),
        "Bottom Left": ("dive_low", False),
        "Bottom Centre": ("crouch", False),
        "Bottom Right": ("dive_low", True)
    }

    def __init__(self, theTotalScore, theDiveDirection):
        self.totalScore = theTotalScore
        self.theDiveDirection = theDiveDirection

        folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Images", "keeper")
        self.images = {}
        for name in ("idle1", "idle2", "jump", "catch", "crouch", "dive_high", "dive_mid", "dive_low"): #for each image name, load the corresponding image file and store it in the images dictionary
            self.images[name] = pygame.image.load(os.path.join(folder, name + ".png")).convert_alpha()

        self.reset() #puts the goalkeeper back in the middle of the goal

    def reset(self): #back to the middle of the goal
        self.x, self.y = self.HOME
        self.targetX, self.targetY = self.HOME
        self.theDiveDirection = ""

    def chooseDive(self, shotZones): #picks a zone at random and aims for its centre
        self.theDiveDirection = random.choice(list(shotZones))
        self.targetX, self.targetY = shotZones[self.theDiveDirection].center #sets the target position to the center of the selected shot zone
        return self.theDiveDirection #returns the selected dive direction

    def update(self): #moves up to SPEED pixels towards the target each frame
        self.x += max(-self.SPEED, min(self.SPEED, self.targetX - self.x))
        self.y += max(-self.SPEED, min(self.SPEED, self.targetY - self.y))

    def draw(self, screen):
        if self.theDiveDirection == "": #waiting: swap between two images
            image = self.images["idle1" if (pygame.time.get_ticks() // 300) % 2 == 0 else "idle2"] #swap between two idle images
        else:
            name, mirrored = self.POSES[self.theDiveDirection] #get the image name and whether to mirror it based on the dive direction
            image = self.images[name]
            if mirrored: #if the image needs to be mirrored, flip it horizontally
                image = pygame.transform.flip(image, True, False)

        screen.blit(image, image.get_rect(center=(self.x, self.y))) #gloves are at the image centre


class MainGame():
    #private buttons (to track placement of buttons on the screen)
    #private background
    #private totalScore
    #private 
    None


class ButtonCreation():
    #private text
    #private x
    #private y
    #private width
    #private height
    #private colour
    #private hoverColour

    def __init__(self, x, y, width, height, text, colour, hover_colour):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text 
        self.colour = colour
        self.hover_colour = hover_colour
        self.font = pygame.font.Font('freesansbold.ttf', 25)

    def draw(self, screen):
        mouse_pos = pygame.mouse.get_pos() #get the position of the mouse
        if self.rect.collidepoint(mouse_pos): #if the mouse position is within the button's rectangle, draw the button with the hover colour and a border
            pygame.draw.rect(screen, self.hover_colour, self.rect, width=5)
        else: #if the mouse position is not within the button's rectangle, draw the button with the normal colour and a border
            pygame.draw.rect(screen, self.colour, self.rect, width=5)

        text_surf = self.font.render(self.text, True, (150, 0, 0)) #render the button's text with the specified font and colour
        screen.blit(text_surf, (self.rect.x + 10, self.rect.y + 10)) #draw the button's text on the screen at the specified position within the button's rectangle

    def is_clicked(self):
        mouse_pos = pygame.mouse.get_pos()
        mouse_click = pygame.mouse.get_pressed()[0] #check if the left mouse button is pressed
        return self.rect.collidepoint(mouse_pos) and mouse_click #returns True if the mouse position is within the button's rectangle and the left mouse button is pressed, indicating that the button has been clicked

    



class MainMenuPanel():
    #private buttons
    #private background
    None


class SettingsPanel():
    #private buttons
    #private background
    None


class CustomisationPanel():
    #private buttons
    #private background
    None


class InstructionsPanel():
    #private buttons
    #private background
    None


class ViewScorePanel():
    #private buttons
    #private background
    None




    # --- TEXTBOX STATE ---
textbox_rect = pygame.Rect(100, 100, 200, 32) 
textbox_active = False
textbox_text = ""
currentUserName = ""
MAX_NAME_LENGTH = 12
textbox_color_inactive = pygame.Color('lightskyblue3')
textbox_color_active = pygame.Color('dodgerblue2')
textbox_color = textbox_color_inactive

def handle_textbox_event(event):
    global textbox_active, textbox_text, textbox_color

    if event.type == pygame.MOUSEBUTTONDOWN:
        if textbox_rect.collidepoint(event.pos):
            textbox_active = True
        else:
            textbox_active = False
        textbox_color = textbox_color_active if textbox_active else textbox_color_inactive #textbox colour is determined if text_box is active or not

    if event.type == pygame.KEYDOWN and textbox_active:
        if event.key == pygame.K_RETURN:
            global currentUserName
            if textbox_text.strip() != "": #validation: a name made only of spaces is rejected
                currentUserName = textbox_text.strip()
                print(currentUserName)
                textbox_text = ""

        elif event.key == pygame.K_BACKSPACE:
            textbox_text = textbox_text[:-1]
        elif event.unicode.isprintable() and len(textbox_text) < MAX_NAME_LENGTH: #validation: length limit
            textbox_text += event.unicode


def draw_textbox(screen):
    font = pygame.font.Font(None, 32)
    # Render text
    txt_surface = font.render(textbox_text, True, textbox_color)

    # Resize box if needed
    textbox_rect.w = max(200, txt_surface.get_width() + 10)

    # Draw text + box
    screen.blit(txt_surface, (textbox_rect.x + 5, textbox_rect.y + 5))
    pygame.draw.rect(screen, textbox_color, textbox_rect, 2)


class Background:

    def __init__(self, image_file, world_width, world_height):

        image_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),image_file)
        self.image = pygame.image.load(image_path).convert()
        self.image = pygame.transform.scale(self.image, (world_width, world_height))
        self.rect = self.image.get_rect(topleft=(0, 0))

    #

    def render(self, screen):
        screen.blit(self.image, (0,0))