import math


WIDTH = 600
HEIGHT = 400
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
MARGIN = 50
WAVE_SPEED = 100
SAMPLES_PER_CYCLE = 32


def wave_points(ang_freq, phase, amplitude):
    width = WIDTH - 2 * MARGIN
    phase_span = ang_freq * width / WAVE_SPEED
    segments = max(width, math.ceil(phase_span * SAMPLES_PER_CYCLE / math.tau))
    dx = width / segments
    dphase = phase_span / segments
    return [
        (MARGIN + i * dx, HEIGHT // 2 + amplitude * math.sin(phase - i * dphase))
        for i in range(segments + 1)
    ]
