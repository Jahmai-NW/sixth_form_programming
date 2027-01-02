import os
import pygame
import classes
from classes import (Player, Background, ButtonCreation, PenaltyTaker, Goalkeeper, draw_textbox, handle_textbox_event)

pygame.init()

screen = pygame.display.set_mode((1000, 600))
pygame.display.set_caption("Final Penalty Shootout")
clock = pygame.time.Clock()
newPlayer = Player(classes.currentUserName, 0, None)

# Backgrounds
mainMenuBG = Background("Images/main_menu.jpg", 1000, 600)
penaltyBG = Background("Images/penalty_background.jpg", 1000, 600)
customisationMenuBG = Background("Images/custMenu.jpg", 1000, 600)
newGameMenuBG = Background("Images/celebration.jpg", 1000, 600)

# Celebration Images
scoredImagePath = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Images", "scoredImage.jpg")
scoredBG = pygame.image.load(scoredImagePath).convert_alpha()
scoredBG = pygame.transform.scale(scoredBG, (1000, 600))

missedImagePath = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Images", "missImage.jpg")
missedBG = pygame.image.load(missedImagePath).convert_alpha()
missedBG = pygame.transform.scale(missedBG, (1000, 600))

# Ball image
ball_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Images", "ball.png")
ballImage = pygame.image.load(ball_path).convert_alpha()
ballImage = pygame.transform.scale(ballImage, (35, 35))

# Main menu title
titleFont = pygame.font.Font("freesansbold.ttf", 70)
titleMessage = titleFont.render("Final Penalty Shootout", True, (255, 215, 60), (168, 33, 32))
titleRect = titleMessage.get_rect(center=(500, 45))

mainMenuFont = pygame.font.Font("freesansbold.ttf", 40)
mainMenuMessage = mainMenuFont.render("Main Menu", True, (64, 170, 157), (168, 33, 32))
mainMenuRect = mainMenuMessage.get_rect(center=(500, 110))

# Other screen titles
creditsFont = pygame.font.Font("freesansbold.ttf", 50)
creditsTitle = creditsFont.render("Credits", True, (235, 235, 235), (18, 18, 22))
creditsTitleRect = creditsTitle.get_rect(center=(500, 45))

messageFont = pygame.font.Font("freesansbold.ttf", 20)
creditsMessage1 = messageFont.render("made by THE big J, Jahmai of course. big up Ms Lassami and Mr Stevens!", True, (255, 255, 255), (120, 0, 35),)
credits1Rect = creditsMessage1.get_rect(center=(500, 300))

customisationFont = pygame.font.Font("freesansbold.ttf", 60)
customisationTitle = customisationFont.render("Customisation", True, (235, 235, 235), (11, 73, 127))
customisationTitleRect = customisationTitle.get_rect(center=(500, 45))

welcomeFont = pygame.font.Font("freesansbold.ttf", 36)

# Buttons
newGameButton = ButtonCreation(400, 200, 200, 50, "   New Game", (255, 195, 0), (0, 128, 128))
loadGameButton = ButtonCreation(400, 255, 200, 50, "   Load Game", (255, 195, 0), (0, 128, 128))

customisationButton = ButtonCreation(
    400, 310, 200, 50, "Customisation", (255, 195, 0), (0, 128, 128)
)
instructionsButton = ButtonCreation(
    400, 365, 200, 50, "  Instructions", (255, 195, 0), (0, 128, 128)
)
viewScoresButton = ButtonCreation(
    400, 420, 200, 50, "  View Scores", (255, 195, 0), (0, 128, 128)
)
settingsButton = ButtonCreation(
    400, 475, 200, 50, "     Settings", (255, 195, 0), (0, 128, 128)
)
quitButton = ButtonCreation(
    800, 500, 100, 50, "  Quit", (10, 26, 47), (212, 162, 0)
)
backtoMainMenuButton = ButtonCreation(
    600, 525, 300, 50, "Back to Main Menu", (10, 26, 47), (212, 162, 0)
)
custbacktoMainMenuButton = ButtonCreation(
    370, 525, 260, 50, "Back to Main Menu", (10, 26, 47), (212, 162, 0)
)
creditsButton = ButtonCreation(
    100, 500, 120, 50, "Credits", (10, 26, 47), (212, 162, 0)
)

team1CustomButton = ButtonCreation(
    100, 110, 200, 40, "Team 1", (104, 178, 17), (47, 159, 221)
)
team2CustomButton = ButtonCreation(
    700, 110, 200, 40, "Team 2", (104, 178, 17), (47, 159, 221)
)
team3CustomButton = ButtonCreation(
    100, 320, 200, 40, "Team 3", (104, 178, 17), (47, 159, 221)
)
team4CustomButton = ButtonCreation(
    700, 320, 200, 40, "Team 4", (104, 178, 17), (47, 159, 221)
)

penaltyTakerGameButton = ButtonCreation(
    400, 300, 200, 50, "Start Game", (255, 195, 0), (0, 128, 128)
)

goalkeeperGameButton = ButtonCreation(
    400, 300, 200, 50, "Start Game", (255, 195, 0), (0, 128, 128)
)

penaltyTaker = PenaltyTaker(0, "")
goalkeeper = Goalkeeper(0, "")

# Match state
MAX_SHOTS = 5
RESULT_TIME = 2000 #milliseconds the goal/miss image stays on screen
shotsTaken = 0
resultImage = None #scoredBG or missedBG while a result is showing
resultUntil = 0
HOLD_TIME = 700 #milliseconds the dive stays visible before the result image
showResultAt = 0

def clicked(button, event):
    #returns True when left mouse button clicked
    return (
        event.type == pygame.MOUSEBUTTONDOWN
        and event.button == 1
        and button.rect.collidepoint(event.pos)
    )


# Drawing functions

def draw_main_menu():
    mainMenuBG.render(screen)
    screen.blit(titleMessage, titleRect)
    screen.blit(mainMenuMessage, mainMenuRect)

    newGameButton.draw(screen)
    loadGameButton.draw(screen)
    customisationButton.draw(screen)
    instructionsButton.draw(screen)
    viewScoresButton.draw(screen)
    settingsButton.draw(screen)
    quitButton.draw(screen)
    creditsButton.draw(screen)
    draw_textbox(screen)

    nameHint = messageFont.render(
        f"Name: {classes.currentUserName}" if classes.currentUserName else "Type your name, press Enter",
        True, (255, 255, 255), (11, 73, 127))
    screen.blit(nameHint, (100, 138))


def draw_new_gamePENALTYTAKER():
    # screen.fill((18, 70, 45))
    newGameMenuBG.render(screen) #render the new game background image on the screen

    if ready_to_play():
        text = f"Welcome {classes.currentUserName}, you play for {newPlayer.selectedTeam}"
    else:
        text = "Enter a name and choose a team first"

    welcomeMessage = welcomeFont.render(
        text,
        True,
        (235, 235, 235),
        (11, 73, 127),
    ) #render the welcome message with the current user's name and selected team using the specified font and colours
     
    welcomeRect = welcomeMessage.get_rect(center=(500, 100))
    screen.blit(welcomeMessage, welcomeRect)

    penaltyTakerGameButton.draw(screen)
    backtoMainMenuButton.draw(screen)


def ready_to_play(): #a name and a team are both needed before a match
    return classes.currentUserName != "" and newPlayer.selectedTeam != None


def start_match(): #resets everything for a new set of penalties
    global shotsTaken, resultImage
    shotsTaken = 0
    resultImage = None
    penaltyTaker.setTotalScore(0)
    penaltyTaker.resetBall()
    goalkeeper.reset()


def update_shootout():
    global shotsTaken, resultImage, resultUntil, showResultAt

    goalkeeper.update() #update the goalkeeper's position each frame

    if resultImage != None: #a result is showing, wait for the time limit
        if pygame.time.get_ticks() >= resultUntil:
            resultImage = None
            penaltyTaker.resetBall()
            goalkeeper.reset()

    elif penaltyTaker.updateBall(): #True only on the frame the ball arrives
        shotsTaken += 1
        if goalkeeper.theDiveDirection == penaltyTaker.getShotDirection():
            resultImage = missedBG
        else:
            resultImage = scoredBG
            penaltyTaker.setTotalScore(penaltyTaker.getTotalScore() + 1)
        showResultAt = pygame.time.get_ticks() + HOLD_TIME
        resultUntil = showResultAt + RESULT_TIME


def draw_penalty_shootout():
    update_shootout()

    if resultImage != None and pygame.time.get_ticks() >= showResultAt: #if the result image is showing and the hold time has passed, draw the result image on the screen
        screen.blit(resultImage, (0, 0))
        return

    penaltyBG.render(screen) #draw the penalty shootout background image on the screen
    goalkeeper.draw(screen) #draw the goalkeeper on the screen
    ballRect = ballImage.get_rect(center=(penaltyTaker.ballX, penaltyTaker.ballY)) #get the rectangle for the ball image centered at the ball's current position
    screen.blit(ballImage, ballRect) #draw the ball image on the screen at the ball's current position

    text = f"Goals: {penaltyTaker.getTotalScore()}   Shots: {shotsTaken}/{MAX_SHOTS}" #display the current number of goals and shots taken on the screen
    if shotsTaken == MAX_SHOTS: #if the maximum number of shots has been taken, display "Full time!" before the score text
        text = "Full time!   " + text
    screen.blit(messageFont.render(text, True, (255, 255, 255), (0, 0, 0)), (20, 20))
    backtoMainMenuButton.draw(screen)


def draw_customisation():
    # screen.fill((11, 73, 127))
    customisationMenuBG.render(screen)
    
    screen.blit(customisationTitle, customisationTitleRect)

    team1CustomButton.draw(screen)
    team2CustomButton.draw(screen)
    team3CustomButton.draw(screen)
    team4CustomButton.draw(screen)
    custbacktoMainMenuButton.draw(screen)


def draw_settings():
    screen.fill((18, 70, 45))
    backtoMainMenuButton.draw(screen)


def draw_instructions():
    screen.fill((18, 70, 45))
    backtoMainMenuButton.draw(screen)


def draw_view_scores():
    screen.fill((18, 70, 45))
    backtoMainMenuButton.draw(screen)


def draw_credits():
    screen.fill((18, 18, 22))
    screen.blit(creditsTitle, creditsTitleRect)
    screen.blit(creditsMessage1, credits1Rect)
    backtoMainMenuButton.draw(screen)


def draw_current_screen():
    if current_screen == "main_menu":
        draw_main_menu()
    elif current_screen == "create_new_game":
        draw_new_gamePENALTYTAKER()
    elif current_screen == "penalty_shootout":
        draw_penalty_shootout()
    elif current_screen == "customisation":
        draw_customisation()
    elif current_screen == "settings":
        draw_settings()
    elif current_screen == "instructions":
        draw_instructions()
    elif current_screen == "view_scores":
        draw_view_scores()
    elif current_screen == "credits":
        draw_credits()


SOUND_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Sounds")
currentTrack = None

def update_music(): #changes the music only when a different track is needed
    global currentTrack
    if current_screen == "penalty_shootout":
        track = "match_theme.ogg"
    else:
        track = "menu_theme.ogg"

    if track != currentTrack:
        pygame.mixer.music.load(os.path.join(SOUND_FOLDER, track))
        pygame.mixer.music.set_volume(0.4) #0.0 is silent, 1.0 is full volume
        pygame.mixer.music.play(-1) #-1 means loop forever
        currentTrack = track
############################################################################

running = True
current_screen = "main_menu"

while running:
    for event in pygame.event.get():
        if current_screen == "main_menu": #textbox only exists on the main menu
            handle_textbox_event(event)
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

            if current_screen == "main_menu":
                if clicked(newGameButton, event):
                    current_screen = "create_new_game"
                elif clicked(loadGameButton, event):
                    print("Loading Previous Slot....")
                elif clicked(customisationButton, event):
                    current_screen = "customisation"
                elif clicked(instructionsButton, event):
                    current_screen = "instructions"
                elif clicked(viewScoresButton, event):
                    current_screen = "view_scores"
                elif clicked(settingsButton, event):
                    current_screen = "settings"
                elif clicked(creditsButton, event):
                    current_screen = "credits"
                elif clicked(quitButton, event):
                    running = False

            elif current_screen == "create_new_game":
                if clicked(penaltyTakerGameButton, event) and ready_to_play():
                    start_match()
                    current_screen = "penalty_shootout"
                elif clicked(backtoMainMenuButton, event):
                    current_screen = "main_menu"

            elif current_screen == "penalty_shootout":
                if resultImage == None and clicked(backtoMainMenuButton, event):
                    current_screen = "main_menu"

                elif (resultImage == None and penaltyTaker.ballMoving == False and shotsTaken < MAX_SHOTS):
                    selectedShot = penaltyTaker.selectShot(event.pos)
                    if selectedShot != None:
                        print("Player selected:", selectedShot)
                        print("Keeper dived:", goalkeeper.chooseDive(penaltyTaker.shotZones))

            elif current_screen == "customisation":
                if clicked(custbacktoMainMenuButton, event):
                    current_screen = "main_menu"

                elif clicked(team1CustomButton, event):
                    print("Team 1 has been chosen!")
                    newPlayer.setSelectedTeam("Team 1")

                elif clicked(team2CustomButton, event):
                    print("Team 2 has been chosen!")
                    newPlayer.setSelectedTeam("Team 2")

                elif clicked(team3CustomButton, event):
                    print("Team 3 has been chosen!")
                    newPlayer.setSelectedTeam("Team 3")

                elif clicked(team4CustomButton, event):
                    print("Team 4 has been chosen!")
                    newPlayer.setSelectedTeam("Team 4")

            elif current_screen in (
                "settings",
                "instructions",
                "view_scores",
                "credits",
            ):
                if clicked(backtoMainMenuButton, event):
                    current_screen = "main_menu"
                    
    update_music()
    draw_current_screen()
    pygame.display.update()
    clock.tick(120)

pygame.quit()

#if player scores, image pops up, time limit