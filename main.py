import pygame

pygame.init()

# Size Customization
#x_squares = int(input("Enter Integer value for the X axis: "))
#y_squares = int(input("Enter Integer value for the Y axis: "))
x_squares = 20
y_squares = 20
SQUARE_SET_X = x_squares
SQUARE_SET_Y = y_squares

screen_slot_list = []

x_slot = 1
y_slot = 1

for x in range(SQUARE_SET_X):
    y_slot = 1
    for y in range(SQUARE_SET_Y):
        screen_slot_list.append((x_slot, y_slot))
        y_slot += 50
    x_slot += 50

# Screen Variables
screen_width = x_squares * 50
screen_height = y_squares * 50
screen_color = "black"
screen = pygame.display.set_mode((screen_width, screen_height))

# Generate Variables
left_generations = 0
right_generations = 0
up_generations = 0
down_generations = 0
grid_location_x = 0
grid_location_y = 0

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

def make_buttons():
    global screen_slot_list
    global button_list
    for slot in screen_slot_list:
        slot_exists = False
        for b in button_list:
            if (b.x, b.y) == slot:
                slot_exists = True
        if not slot_exists:
            button_list.append(pygame.Rect(slot[0], slot[1], 48, 48))
            print(slot)
            color_list.append(DEFAULT_BUTTON_COLOR)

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
            if event.key == pygame.K_UP:
                for i, button in enumerate(button_list):
                    button_list[i] = pygame.Rect(button.x, button.y + 50, button.width, button.height)
                make_buttons()
            elif event.key == pygame.K_DOWN:
                for i, button in enumerate(button_list):
                    button_list[i] = pygame.Rect(button.x, button.y - 50, button.width, button.height)
                make_buttons()
            elif event.key == pygame.K_RIGHT:
                for i, button in enumerate(button_list):
                    button_list[i] = pygame.Rect(button.x - 50, button.y, button.width, button.height)
                make_buttons()
            elif event.key == pygame.K_LEFT:
                for i, button in enumerate(button_list):
                    button_list[i] = pygame.Rect(button.x + 50, button.y, button.width, button.height)
                make_buttons()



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
