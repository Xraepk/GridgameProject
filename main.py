import pygame

pygame.init()

# Size Customization
#x_squares = int(input("Enter Integer value for the X axis: "))
#y_squares = int(input("Enter Integer value for the Y axis: "))
x_squares = 10
y_squares = 10

# Screen Variables
SCREEN_WIDTH = x_squares * 50
SCREEN_HEIGHT = y_squares * 50 + 50
screen_color = "black"
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

# Button Control Variables
button_list = []
color_list = []
DEFAULT_BUTTON_COLOR = (130, 130, 130)

# Selection Variables
selection_index = -1
selecting = False

x_coord = 1
y_coord = 1

for x_square in range(x_squares):
    y_coord = 1
    for y_square in range(y_squares):
        button_list.append(pygame.Rect(x_coord, y_coord, 48, 48))
        color_list.append(DEFAULT_BUTTON_COLOR)
        y_coord += 50
    x_coord += 50

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            for i, button in enumerate(button_list):
                if button.collidepoint(pygame.mouse.get_pos()):
                    if selection_index == i:
                        if selecting:
                            selecting = False
                        else:
                            selecting = True
                    else:
                        selection_index = i
                        selecting = True
        if event.type == pygame.KEYDOWN:
            if selecting:
                if event.key == pygame.K_1:
                    color_list[selection_index] = "tan"
                elif event.key == pygame.K_2:
                    color_list[selection_index] = "red"
                elif event.key == pygame.K_3:
                    color_list[selection_index] = "green"

    clock = pygame.time.Clock()
    fps = 60
    # Inside the loop:
    clock.tick(fps)

    selection_box = pygame.Rect(button_list[selection_index].x - 1, button_list[selection_index].y - 1, 50, 50)

    screen.fill(screen_color)

    if selecting:
        pygame.draw.rect(screen, "white", selection_box)

    for i, button in enumerate(button_list):
        pygame.draw.rect(screen, color_list[i], button)

    pygame.display.flip()

pygame.quit()
