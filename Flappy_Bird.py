from ursina import *

app = Ursina()
Sky()

background = Entity(model='quad', texture='assets/bg.png', scale=(40, 20), z=1)



score = 0
score_text = Text(text=f"Score: {score}", position=(-0.70, 0.45), scale=2)

bird = Animation('assets/bird_blue', scale=2, collider='box')
bird_velocity = 10



camera.orthographic = True
camera.fov = 20

def update():
    global score

    bird.y -= 0.07

    for pipe in pipes:
        pipe.x -= 0.05

        # Scoring logic for top pipes only
        if pipe.y > 0 and pipe.x < bird.x and hasattr(pipe, 'scored') and not pipe.scored:
            pipe.scored = True
            score += 1
            score_text.text = f"Score: {score}"

    # Out of bounds
    if bird.y < -10 or bird.y > 10:
        quit()

    # Collision
    if bird.intersects().hit:
        quit()


def input(key):
    if key == 'space':
        bird.y = bird.y + 3

pipes = []

pipe_texture = load_texture('assets/pipe_texture.png')
pipe = Entity(model='quad' 
              , color=color.green
              , texture='white_cube'
              , position=(20, 10)
              , scale=(3, 15, 1),
                collider='box') 


def createPipes():
    newY = random.randint(4, 12)
    newPipeTop = duplicate(pipe, y=newY)
    newPipeTop.scored = False  # Mark this pipe for scoring

    newPipeBottom = duplicate(pipe, y=newY - 23)

    pipes.append(newPipeTop)
    pipes.append(newPipeBottom)

    invoke(createPipes, delay=5)



createPipes( )
app.run()