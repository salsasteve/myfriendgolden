import pygame
from typing import Callable
from dataclasses import dataclass

@dataclass
class InputState:
    movement: list[bool]
    clicking: bool
    right_clicking: bool
    shift: bool

class InputManager:
    """Handles input events and delegates to appropriate handlers."""
    
    def __init__(self) -> None:
        self.state = InputState(
            movement=[False, False, False, False],
            clicking=False,
            right_clicking=False,
            shift=False
        )
        
        # Event handlers
        self.on_tile_group_change: Callable[[int], None] = lambda x: None
        self.on_tile_variant_change: Callable[[int], None] = lambda x: None
        self.on_place_tile: Callable[[tuple[float, float]], None] = lambda x: None
        self.on_remove_tile: Callable[[tuple[float, float]], None] = lambda x: None
    
    def handle_keydown(self, event: pygame.event.Event) -> None:
        """Handle key press events."""
        key_map = {
            pygame.K_a: lambda: self._set_movement(0, True),
            pygame.K_d: lambda: self._set_movement(1, True),
            pygame.K_w: lambda: self._set_movement(2, True),
            pygame.K_s: lambda: self._set_movement(3, True),
        }
        
        if event.key in key_map:
            key_map[event.key]()
        elif event.key in (pygame.K_LSHIFT, pygame.K_RSHIFT):
            self.state.shift = True
    
    def handle_keyup(self, event: pygame.event.Event) -> None:
        """Handle key release events."""
        key_map = {
            pygame.K_a: lambda: self._set_movement(0, False),
            pygame.K_d: lambda: self._set_movement(1, False),
            pygame.K_w: lambda: self._set_movement(2, False),
            pygame.K_s: lambda: self._set_movement(3, False),
        }
        
        if event.key in key_map:
            key_map[event.key]()
        elif event.key in (pygame.K_LSHIFT, pygame.K_RSHIFT):
            self.state.shift = False

    def _set_movement(self, index: int, value: bool) -> None:
        """Helper method to set movement state."""
        self.state.movement[index] = value

    def handle_mouse_wheel(self, event: pygame.event.Event) -> None:
        """Handle mouse wheel events."""
        direction = 1 if event.y < 0 else -1
        
        if self.state.shift:
            self.on_tile_variant_change(direction)
        else:
            self.on_tile_group_change(direction)
    
    def handle_mouse_button_down(self, event: pygame.event.Event) -> None:
        """Handle mouse button events."""
        if event.button == 1:
            self.state.clicking = True
        elif event.button in (2, 3):
            self.state.right_clicking = True
    
    def handle_mouse_button_up(self, event: pygame.event.Event) -> None:
        """Handle mouse button events."""
        if event.button == 1:
            self.state.clicking = False
        elif event.button in (2, 3):
            self.state.right_clicking = False

def main() -> None:
    """Test the input manager with print statements."""
    pygame.init()
    screen = pygame.display.set_mode((400, 300))
    pygame.display.set_caption("Input Manager Test")
    clock = pygame.time.Clock()
    
    # Create input manager and set up test handlers
    input_manager = InputManager()
    
    # Set up test event handlers
    def test_tile_group_change(direction: int) -> None:
        print(f"TEST: Tile group change called with direction {direction}")
    
    def test_tile_variant_change(direction: int) -> None:
        print(f"TEST: Tile variant change called with direction {direction}")
    
    def test_place_tile(pos: tuple[float, float]) -> None:
        print(f"TEST: Place tile called with position {pos}")
    
    def test_remove_tile(pos: tuple[float, float]) -> None:
        print(f"TEST: Remove tile called with position {pos}")
    
    # Connect the test handlers
    input_manager.on_tile_group_change = test_tile_group_change
    input_manager.on_tile_variant_change = test_tile_variant_change
    input_manager.on_place_tile = test_place_tile
    input_manager.on_remove_tile = test_remove_tile
    
    print("Input Manager Test Started")
    print("Controls:")
    print("  WASD: Movement")
    print("  Shift: Modifier key")
    print("  Mouse wheel: Tile group/variant cycling")
    print("  Left click: Place tile")
    print("  Right/Middle click: Remove tile")
    print("  ESC: Quit")
    print("-" * 50)
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                print("Quit event received")
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                    print("ESC pressed - quitting")
                else:
                    input_manager.handle_keydown(event)
            elif event.type == pygame.KEYUP:
                input_manager.handle_keyup(event)
            elif event.type == pygame.MOUSEWHEEL:
                input_manager.handle_mouse_wheel(event)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                input_manager.handle_mouse_button_down(event)
                # Test tile placement/removal
                mouse_pos = pygame.mouse.get_pos()
                if input_manager.state.clicking:
                    input_manager.on_place_tile(mouse_pos)
                elif input_manager.state.right_clicking:
                    input_manager.on_remove_tile(mouse_pos)
            elif event.type == pygame.MOUSEBUTTONUP:
                input_manager.handle_mouse_button_up(event)
        
        # Print current state periodically
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:  # Press space to see current state
            print(f"Current state: {input_manager.state}")
        
        # Clear screen
        screen.fill((50, 50, 50))
        pygame.display.flip()
        clock.tick(60)
    
    pygame.quit()
    print("Input Manager Test Ended")


if __name__ == "__main__":
    main()