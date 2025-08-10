import pytest
import pygame
from unittest.mock import Mock, patch
from src.input_manager import InputManager, InputState


class TestInputState:
    """Test the InputState dataclass."""
    
    def test_input_state_creation(self):
        state = InputState(
            movement=[False, False, False, False],
            clicking=False,
            right_clicking=False,
            shift=False
        )
        
        assert state.movement == [False, False, False, False]
        assert state.clicking is False
        assert state.right_clicking is False
        assert state.shift is False


class TestInputManager:
    """Test the InputManager class."""
    
    @pytest.fixture
    def input_manager(self):
        """Create a fresh InputManager for each test."""
        return InputManager()
    
    @pytest.fixture
    def mock_event(self):
        """Create a mock pygame event."""
        event = Mock()
        return event
    
    def test_input_manager_initialization(self, input_manager):
        """Test that InputManager initializes correctly."""
        assert input_manager.state.movement == [False, False, False, False]
        assert input_manager.state.clicking is False
        assert input_manager.state.right_clicking is False
        assert input_manager.state.shift is False
        
        # Test that event handlers are callable
        assert callable(input_manager.on_tile_group_change)
        assert callable(input_manager.on_tile_variant_change)
        assert callable(input_manager.on_place_tile)
        assert callable(input_manager.on_remove_tile)
    
    def test_handle_keydown_movement_keys(self, input_manager, mock_event):
        """Test movement key handling on keydown."""
        # Test A key (movement[0])
        mock_event.key = pygame.K_a
        input_manager.handle_keydown(mock_event)
        assert input_manager.state.movement[0] is True
        
        # Test D key (movement[1])
        mock_event.key = pygame.K_d
        input_manager.handle_keydown(mock_event)
        assert input_manager.state.movement[1] is True
        
        # Test W key (movement[2])
        mock_event.key = pygame.K_w
        input_manager.handle_keydown(mock_event)
        assert input_manager.state.movement[2] is True
        
        # Test S key (movement[3])
        mock_event.key = pygame.K_s
        input_manager.handle_keydown(mock_event)
        assert input_manager.state.movement[3] is True
    
    def test_handle_keydown_shift_keys(self, input_manager, mock_event):
        """Test shift key handling on keydown."""
        # Test left shift
        mock_event.key = pygame.K_LSHIFT
        input_manager.handle_keydown(mock_event)
        assert input_manager.state.shift is True
        
        # Reset and test right shift
        input_manager.state.shift = False
        mock_event.key = pygame.K_RSHIFT
        input_manager.handle_keydown(mock_event)
        assert input_manager.state.shift is True
    
    def test_handle_keyup_movement_keys(self, input_manager, mock_event):
        """Test movement key handling on keyup."""
        # Set all movement to True first
        input_manager.state.movement = [True, True, True, True]
        
        # Test A key (movement[0])
        mock_event.key = pygame.K_a
        input_manager.handle_keyup(mock_event)
        assert input_manager.state.movement[0] is False
        
        # Test D key (movement[1])
        mock_event.key = pygame.K_d
        input_manager.handle_keyup(mock_event)
        assert input_manager.state.movement[1] is False
        
        # Test W key (movement[2])
        mock_event.key = pygame.K_w
        input_manager.handle_keyup(mock_event)
        assert input_manager.state.movement[2] is False
        
        # Test S key (movement[3])
        mock_event.key = pygame.K_s
        input_manager.handle_keyup(mock_event)
        assert input_manager.state.movement[3] is False
    
    def test_handle_keyup_shift_keys(self, input_manager, mock_event):
        """Test shift key handling on keyup."""
        # Set shift to True first
        input_manager.state.shift = True
        
        # Test left shift
        mock_event.key = pygame.K_LSHIFT
        input_manager.handle_keyup(mock_event)
        assert input_manager.state.shift is False
        
        # Set shift to True and test right shift
        input_manager.state.shift = True
        mock_event.key = pygame.K_RSHIFT
        input_manager.handle_keyup(mock_event)
        assert input_manager.state.shift is False
    
    def test_handle_mouse_wheel_without_shift(self, input_manager, mock_event):
        """Test mouse wheel handling without shift modifier."""
        # Mock the event handler
        input_manager.on_tile_group_change = Mock()
        
        # Test scroll up (y > 0)
        mock_event.y = 1
        input_manager.handle_mouse_wheel(mock_event)
        input_manager.on_tile_group_change.assert_called_with(-1)
        
        # Test scroll down (y < 0)
        mock_event.y = -1
        input_manager.handle_mouse_wheel(mock_event)
        input_manager.on_tile_group_change.assert_called_with(1)
    
    def test_handle_mouse_wheel_with_shift(self, input_manager, mock_event):
        """Test mouse wheel handling with shift modifier."""
        input_manager.state.shift = True
        input_manager.on_tile_variant_change = Mock()
        
        # Test scroll up (y > 0)
        mock_event.y = 1
        input_manager.handle_mouse_wheel(mock_event)
        input_manager.on_tile_variant_change.assert_called_with(-1)
        
        # Test scroll down (y < 0)
        mock_event.y = -1
        input_manager.handle_mouse_wheel(mock_event)
        input_manager.on_tile_variant_change.assert_called_with(1)
    
    def test_handle_mouse_button_down(self, input_manager, mock_event):
        """Test mouse button down handling."""
        # Test left click (button 1)
        mock_event.button = 1
        input_manager.handle_mouse_button_down(mock_event)
        assert input_manager.state.clicking is True
        assert input_manager.state.right_clicking is False
        
        # Reset state
        input_manager.state.clicking = False
        
        # Test right click (button 3)
        mock_event.button = 3
        input_manager.handle_mouse_button_down(mock_event)
        assert input_manager.state.clicking is False
        assert input_manager.state.right_clicking is True
        
        # Reset state
        input_manager.state.right_clicking = False
        
        # Test middle click (button 2)
        mock_event.button = 2
        input_manager.handle_mouse_button_down(mock_event)
        assert input_manager.state.clicking is False
        assert input_manager.state.right_clicking is True
    
    def test_handle_mouse_button_up(self, input_manager, mock_event):
        """Test mouse button up handling."""
        # Set initial state
        input_manager.state.clicking = True
        input_manager.state.right_clicking = True
        
        # Test left click release (button 1)
        mock_event.button = 1
        input_manager.handle_mouse_button_up(mock_event)
        assert input_manager.state.clicking is False
        assert input_manager.state.right_clicking is True  # Should remain True
        
        # Test right click release (button 3)
        mock_event.button = 3
        input_manager.handle_mouse_button_up(mock_event)
        assert input_manager.state.right_clicking is False
        
        # Test middle click release (button 2)
        input_manager.state.right_clicking = True
        mock_event.button = 2
        input_manager.handle_mouse_button_up(mock_event)
        assert input_manager.state.right_clicking is False
    
    def test_event_handlers_are_called(self, input_manager):
        """Test that event handlers can be assigned and called."""
        # Create mock handlers
        tile_group_handler = Mock()
        tile_variant_handler = Mock()
        place_tile_handler = Mock()
        remove_tile_handler = Mock()
        
        # Assign handlers
        input_manager.on_tile_group_change = tile_group_handler
        input_manager.on_tile_variant_change = tile_variant_handler
        input_manager.on_place_tile = place_tile_handler
        input_manager.on_remove_tile = remove_tile_handler
        
        # Test that handlers can be called
        input_manager.on_tile_group_change(1)
        tile_group_handler.assert_called_with(1)
        
        input_manager.on_tile_variant_change(-1)
        tile_variant_handler.assert_called_with(-1)
        
        input_manager.on_place_tile((100, 200))
        place_tile_handler.assert_called_with((100, 200))
        
        input_manager.on_remove_tile((50, 75))
        remove_tile_handler.assert_called_with((50, 75))
    
    def test_unknown_keys_do_nothing(self, input_manager, mock_event):
        """Test that unknown keys don't change state."""
        initial_state = InputState(
            movement=[False, False, False, False],
            clicking=False,
            right_clicking=False,
            shift=False
        )
        
        # Test unknown key
        mock_event.key = pygame.K_z  # Not handled
        input_manager.handle_keydown(mock_event)
        
        # State should remain unchanged
        assert input_manager.state.movement == initial_state.movement
        assert input_manager.state.clicking == initial_state.clicking
        assert input_manager.state.right_clicking == initial_state.right_clicking
        assert input_manager.state.shift == initial_state.shift
    
    def test_unknown_mouse_buttons_do_nothing(self, input_manager, mock_event):
        """Test that unknown mouse buttons don't change state."""
        initial_clicking = input_manager.state.clicking
        initial_right_clicking = input_manager.state.right_clicking
        
        # Test unknown mouse button
        mock_event.button = 5  # Not handled
        input_manager.handle_mouse_button_down(mock_event)
        
        # State should remain unchanged
        assert input_manager.state.clicking == initial_clicking
        assert input_manager.state.right_clicking == initial_right_clicking


class TestInputManagerIntegration:
    """Integration tests for InputManager."""
    
    @pytest.fixture
    def input_manager_with_handlers(self):
        """Create InputManager with mock handlers."""
        input_manager = InputManager()
        input_manager.on_tile_group_change = Mock()
        input_manager.on_tile_variant_change = Mock()
        input_manager.on_place_tile = Mock()
        input_manager.on_remove_tile = Mock()
        return input_manager
    
    def test_shift_modifier_affects_mouse_wheel(self, input_manager_with_handlers):
        """Test that shift modifier changes mouse wheel behavior."""
        mock_event = Mock()
        mock_event.y = 1
        
        # Without shift - should call tile group change
        input_manager_with_handlers.state.shift = False
        input_manager_with_handlers.handle_mouse_wheel(mock_event)
        input_manager_with_handlers.on_tile_group_change.assert_called_with(-1)
        assert not input_manager_with_handlers.on_tile_variant_change.called
        
        # Reset mocks
        input_manager_with_handlers.on_tile_group_change.reset_mock()
        input_manager_with_handlers.on_tile_variant_change.reset_mock()
        
        # With shift - should call tile variant change
        input_manager_with_handlers.state.shift = True
        input_manager_with_handlers.handle_mouse_wheel(mock_event)
        input_manager_with_handlers.on_tile_variant_change.assert_called_with(-1)
        assert not input_manager_with_handlers.on_tile_group_change.called


if __name__ == "__main__":
    pytest.main([__file__])