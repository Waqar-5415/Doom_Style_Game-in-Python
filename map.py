import pygame as pg

_ = False
mini_map = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, _, _, _, _, _, _, _, _, _, _, _, _, _, _, 1],
    # rest unchanged
]


class Map:
    def __init__(self, game):
        self.game = game
        self.mini_map = mini_map
        self.world_map = {}
        self.rows = len(self.mini_map)
        self.cols = len(self.mini_map[0])
        self.get_map()

    def get_map(self):
        for j, row in enumerate(self.mini_map):
            for i, value in enumerate(row):
                if value:
                    self.world_map[(i, j)] = value

    def draw(self):
        for pos in self.world_map:
            pg.draw.rect(
                self.game.screen,
                'darkgray',
                (pos[0] * 100, pos[1] * 100, 100, 100),
                2
            )

    def draw_minimap(self):
        mini_scale = 5

        # walls
        for (x, y) in self.world_map:
            pg.draw.rect(
                self.game.screen,
                (200, 200, 200),
                (x * mini_scale, y * mini_scale, mini_scale, mini_scale)
            )

        # player
        px, py = self.game.player.map_pos
        pg.draw.circle(
            self.game.screen,
            (0, 255, 0),
            (px * mini_scale, py * mini_scale),
            3
        )

        # enemies
        for npc in self.game.object_handler.npc_list:
            if npc.alive:
                nx, ny = npc.map_pos
                pg.draw.circle(
                    self.game.screen,
                    (255, 0, 0),
                    (nx * mini_scale, ny * mini_scale),
                    3
                )

    def draw_enemy_paths(self):
        mini_scale = 5

        for npc in self.game.object_handler.npc_list:
            if not npc.alive:
                continue

            path = self.game.pathfinding.get_full_path(
                npc.map_pos,
                self.game.player.map_pos
            )

            if not path:
                continue

            for x, y in path:
                pg.draw.rect(
                    self.game.screen,
                    (0, 0, 255),  # blue path
                    (x * mini_scale, y * mini_scale, mini_scale, mini_scale),
                    1
                )