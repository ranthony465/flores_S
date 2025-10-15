import json
import pygame
import sys

def draw_from_json(json_file):
    # Cargar regiones
    with open(json_file) as f:
        regions = json.load(f)

    # Calcular límites
    all_points = [(p[0], p[1]) for r in regions for p in r['contour']]
    min_x, max_x = min(p[0] for p in all_points), max(p[0] for p in all_points)
    min_y, max_y = min(p[1] for p in all_points), max(p[1] for p in all_points)

    width, height = max_x - min_x, max_y - min_y
    scale = min(600 / width if width else 1,
                600 / height if height else 1)
    center_x, center_y = (min_x + max_x) / 2, (min_y + max_y) / 2

    # Iniciar pygame
    pygame.init()
    screen = pygame.display.set_mode((800, 800))
    pygame.display.set_caption("Sunflowers")
    clock = pygame.time.Clock()

    # Convertir regiones a polígonos escalados
    polygons = []
    for region in regions:
        try:
            color = tuple(int(c) for c in region['color'][:3])
        except Exception:
            color = (255, 255, 255)

        points = [((p[0] - center_x) * scale + 400,
                   (center_y - p[1]) * scale + 400) for p in region['contour']]

        polygons.append((points, color))

    # Animación: dibuja uno por uno
    index = 0
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill((0, 0, 0))

        # Dibujar progresivamente
        for i in range(index):
            pygame.draw.polygon(screen, polygons[i][1], polygons[i][0])

        pygame.display.flip()
        clock.tick(144)  # 120 FPS

        if index < len(polygons):
            index += 1  # siguiente polígono

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    draw_from_json("sunflowers.json")
