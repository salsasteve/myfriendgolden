end goal


src/
├── __init__.py
├── main.py
├── game.py              # Main game class
├── input_manager.py     # Input handling
├── utils.py             # Utility functions
├── scenes/              # Game scenes/states
│   ├── __init__.py
│   ├── game_scene.py
│   ├── menu_scene.py
│   └── pause_scene.py
├── entities/            # Game entities
│   ├── __init__.py
│   ├── player.py
│   ├── enemy.py
│   └── base.py
├── systems/             # Game systems (optional ECS)
│   ├── __init__.py
│   ├── physics.py
│   ├── rendering.py
│   └── collision.py
├── components/          # ECS components (optional)
│   ├── __init__.py
│   ├── position.py
│   └── velocity.py
└── world/               # World-related code
    ├── __init__.py
    ├── tilemap.py
    └── clouds.py


from abc import ABC, abstractmethod
from typing import Any, Dict, List, Type, TypeVar, Generic

T = TypeVar('T')


class Component:
    """Base class for all components."""
    pass


class Entity:
    """Entity that can hold components."""
    
    def __init__(self, entity_id: int) -> None:
        self.id = entity_id
        self.components: Dict[Type[Component], Component] = {}
    
    def add_component(self, component: Component) -> None:
        self.components[type(component)] = component
    
    def get_component(self, component_type: Type[T]) -> T:
        return self.components.get(component_type)
    
    def has_component(self, component_type: Type[Component]) -> bool:
        return component_type in self.components


class System(ABC):
    """Base class for all systems."""
    
    @abstractmethod
    def update(self, entities: List[Entity], dt: float) -> None:
        pass


# Example components
class PositionComponent(Component):
    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y


class VelocityComponent(Component):
    def __init__(self, vx: float, vy: float) -> None:
        self.vx = vx
        self.vy = vy


class RenderComponent(Component):
    def __init__(self, sprite: Any) -> None:
        self.sprite = sprite

import pygame
from typing import Optional

from input_manager import InputManager
from scenes import Scene, GameScene
from utils import load_image, load_images


class Game:
    def __init__(self) -> None:
        pygame.init()
        self.screen = pygame.display.set_mode((800, 600))
        pygame.display.set_caption("Solz")
        self.display = pygame.Surface((320, 240))
        self.clock = pygame.time.Clock()
        
        # Load all assets
        self.assets = self._load_assets()
        
        # Initialize systems
        self.input = InputManager(self)
        
        # Scene management
        self.current_scene: Optional[Scene] = None
        self.scene_stack: list[Scene] = []
        
        # Start with game scene
        self.push_scene(GameScene(self))
    
    def _load_assets(self) -> dict:
        """Load all game assets."""
        return {
            "decor": load_images("tiles/decor"),
            "grass": load_images("tiles/grass"),
            "stone": load_images("tiles/stone"),
            "large_decor": load_images("tiles/large_decor"),
            "player": load_image("entities/player.png"),
            "background": load_image("background.png"),
            "clouds": load_images("clouds/"),
        }
    
    def push_scene(self, scene: Scene) -> None:
        """Push a new scene onto the stack."""
        if self.current_scene:
            self.scene_stack.append(self.current_scene)
        self.current_scene = scene
    
    def pop_scene(self) -> None:
        """Pop the current scene and return to previous."""
        if self.scene_stack:
            self.current_scene = self.scene_stack.pop()
    
    def run(self) -> None:
        """Main game loop."""
        while True:
            dt = self.clock.tick(60) / 1000.0  # Delta time in seconds
            
            # Handle events
            for event in pygame.event.get():
                if self.current_scene:
                    self.current_scene.handle_event(event)
            
            # Update
            self.input.update()
            if self.current_scene:
                self.current_scene.update(dt)
            
            # Render
            self.display.fill((135, 206, 235))
            if self.current_scene:
                self.current_scene.render(self.display)
            
            # Display
            self.screen.blit(pygame.transform.scale(self.display, self.screen.get_size()))
            pygame.display.update()

import sys
from typing import TYPE_CHECKING

import pygame

if TYPE_CHECKING:
    from game import Game


class InputManager:
    """Handles all input for the game."""
    
    def __init__(self, game: "Game") -> None:
        self.game = game
        self.movement = [False, False]
        self.keys_pressed = set()
        self.keys_just_pressed = set()
        self.keys_just_released = set()
    
    def update(self) -> None:
        """Update input state each frame."""
        self.keys_just_pressed.clear()
        self.keys_just_released.clear()
    
    def handle_event(self, event: pygame.event.Event) -> None:
        """Handle pygame events."""
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            self._handle_keydown(event)
        elif event.type == pygame.KEYUP:
            self._handle_keyup(event)
    
    def _handle_keydown(self, event: pygame.event.Event) -> None:
        if event.key not in self.keys_pressed:
            self.keys_just_pressed.add(event.key)
        self.keys_pressed.add(event.key)
        
        if event.key == pygame.K_a:
            self.movement[0] = True
        elif event.key == pygame.K_d:
            self.movement[1] = True
        elif event.key in (pygame.K_SPACE, pygame.K_w):
            # Signal jump to current scene instead of directly modifying player
            if hasattr(self.game.current_scene, 'player'):
                self.game.current_scene.player.velocity[1] = -3.0
    
    def _handle_keyup(self, event: pygame.event.Event) -> None:
        self.keys_pressed.discard(event.key)
        self.keys_just_released.add(event.key)
        
        if event.key == pygame.K_a:
            self.movement[0] = False
        elif event.key == pygame.K_d:
            self.movement[1] = False
    
    def is_pressed(self, key: int) -> bool:
        return key in self.keys_pressed
    
    def just_pressed(self, key: int) -> bool:
        return key in self.keys_just_pressed

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from game import Game

import pygame


class Scene(ABC):
    """Base class for all game scenes/states."""
    
    def __init__(self, game: "Game") -> None:
        self.game = game
    
    @abstractmethod
    def update(self, dt: float) -> None:
        """Update scene logic."""
        pass
    
    @abstractmethod
    def render(self, surface: pygame.Surface) -> None:
        """Render scene to surface."""
        pass
    
    @abstractmethod
    def handle_event(self, event: pygame.event.Event) -> None:
        """Handle pygame events."""
        pass


class GameScene(Scene):
    """Main gameplay scene."""
    
    def __init__(self, game: "Game") -> None:
        super().__init__(game)
        from entities import PhysicalEntity
        from tilemap import TileMap
        from clouds import Clouds
        
        self.clouds = Clouds(game.assets["clouds"], count=16)
        self.player = PhysicalEntity("player", (50, 50), (8, 15))
        self.tilemap = TileMap(16)
        self.scroll = [0.0, 0.0]
        
    def update(self, dt: float) -> None:
        self._update_camera()
        self.clouds.update()
        player_movement = (self.game.input.movement[1] - self.game.input.movement[0], 0)
        self.player.update(self.tilemap, player_movement)
    
    def render(self, surface: pygame.Surface) -> None:
        render_scroll = (int(self.scroll[0]), int(self.scroll[1]))
        
        surface.blit(self.game.assets["background"], (0, 0))
        self.clouds.render(surface, offset=render_scroll)
        self.tilemap.render(surface, self.game.assets, offset=render_scroll)
        self.player.render(surface, self.game.assets["player"], offset=render_scroll)
    
    def handle_event(self, event: pygame.event.Event) -> None:
        self.game.input.handle_event(event)
    
    def _update_camera(self) -> None:
        self.scroll[0] += (
            self.player.rect().centerx - self.game.display.get_width() / 2 - self.scroll[0]
        ) / 30
        self.scroll[1] += (
            self.player.rect().centery - self.game.display.get_height() / 2 - self.scroll[1]
        ) / 30

