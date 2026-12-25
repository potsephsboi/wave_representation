import math
import threading

import pygame

from helper import BLACK, HEIGHT, MARGIN, WHITE, WIDTH, wave_points


FPS = 60
MAX_ANG_FREQ = 60
AMPLITUDE = 50
AMPLITUDE_HALF_LIFE = 30
FREQ_CHANGED = pygame.event.custom_type()


def draw(win, ang_freq, phase, amplitude):
    win.fill(WHITE)
    pygame.draw.line(win, BLACK, (MARGIN, HEIGHT // 2), (WIDTH - MARGIN, HEIGHT // 2))
    if ang_freq:
        pygame.draw.aalines(win, BLACK, False, wave_points(ang_freq, phase, amplitude))
    pygame.display.update()


def main(decreasing):
    win = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()
    ang_freq = 10
    phase = 0
    amplitude = AMPLITUDE
    threading.Thread(target=update_freq, daemon=True).start()

    while True:
        dt = clock.tick(FPS) / 1000
        phase = (phase + ang_freq * dt) % math.tau
        if decreasing:
            amplitude *= 0.5 ** (dt / AMPLITUDE_HALF_LIFE)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            elif event.type == FREQ_CHANGED:
                ang_freq = event.ang_freq
            elif event.type == pygame.MOUSEBUTTONUP:
                amplitude = AMPLITUDE

        draw(win, ang_freq, phase, amplitude)


def update_freq():
    while True:
        try:
            freq = float(input(f'Angular frequency (0-{MAX_ANG_FREQ} rad/s): '))
        except EOFError:
            return
        except ValueError:
            print('Enter a number.')
            continue

        if not 0 <= freq <= MAX_ANG_FREQ:
            print(f'Frequency must be between 0 and {MAX_ANG_FREQ} rad/s.')
            continue
        pygame.event.post(pygame.event.Event(FREQ_CHANGED, ang_freq=freq))


if __name__ == '__main__':
    while True:
        is_decr = input('Should oscillation be decreasing? y/n ').strip().upper()
        if is_decr in ('Y', 'N'):
            break
        print('please answer y (yes) or n (no)')
    main(is_decr == 'Y')
    pygame.quit()
