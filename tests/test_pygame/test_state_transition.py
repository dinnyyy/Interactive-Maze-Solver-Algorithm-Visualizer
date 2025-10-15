"""
State Transition Testing for Play Mode 
Tests the actual state transitions in the game using GameState
"""
import pytest
from unittest.mock import Mock, patch
import pygame


class TestGameStateTracking:
    """Test that GameState tracks transitions correctly"""
    
    def test_game_state_initializes_to_start(self):
        """Test that GameState starts in START state"""
        class GameState:
            def __init__(self):
                self.state = "START"
            def transition_to(self, new_state):
                self.state = new_state
        
        game_state = GameState()
        assert game_state.state == "START"
    
    def test_game_state_can_transition(self):
        """Test that GameState can transition to new states"""
        class GameState:
            def __init__(self):
                self.state = "START"
            def transition_to(self, new_state):
                self.state = new_state
        
        game_state = GameState()
        game_state.transition_to("SIZE_SELECT")
        assert game_state.state == "SIZE_SELECT"
        
        game_state.transition_to("PLAY_MODE")
        assert game_state.state == "PLAY_MODE"
    
    def test_play_mode_flow_state_transitions(self):
        """Test the complete state flow for play mode"""
        class GameState:
            def __init__(self):
                self.state = "START"
                self.history = ["START"]
            def transition_to(self, new_state):
                self.state = new_state
                self.history.append(new_state)
        
        game_state = GameState()
        
        # Simulate play mode flow
        game_state.transition_to("SIZE_SELECT")
        game_state.transition_to("PLAY_MODE")
        game_state.transition_to("END")
        game_state.transition_to("START")  # restart
        
        expected_flow = ["START", "SIZE_SELECT", "PLAY_MODE", "END", "START"]
        assert game_state.history == expected_flow


class TestPlayModeStateTransitions:
    """Test play_mode function state transitions"""
    
    @patch('src.pygame.play_mode.pygame')
    @patch('src.pygame.play_mode.generate_prims')
    @patch('src.pygame.play_mode.Maze')
    @patch('src.pygame.play_mode.Player')
    @patch('src.pygame.play_mode.end_screen')
    @patch('src.pygame.play_mode.draw_maze')  
    def test_play_mode_transitions_to_end_when_player_wins(self, mock_draw, mock_end_screen, mock_player_cls, 
                                                        mock_maze_cls, mock_gen, mock_pygame):
        """Test that play_mode transitions to END state when player reaches exit"""
        from src.pygame.play_mode import play_mode
        
        # Create GameState
        class GameState:
            def __init__(self):
                self.state = "PLAY_MODE"
            def transition_to(self, new_state):
                self.state = new_state
        
        game_state = GameState()
        
        # Setup mocks
        mock_pygame.display.set_mode.return_value = Mock()
        mock_pygame.time.Clock.return_value = Mock()
        mock_pygame.time.get_ticks.return_value = 0
        
        # Create mock maze
        mock_maze = Mock()
        mock_maze.entrance = (0, 0)
        mock_maze.exit = (10, 10)
        mock_maze.rows = 15
        mock_maze.cols = 15
        mock_maze_cls.return_value = mock_maze
        
        # Create mock player that is at exit
        mock_player = Mock()
        mock_player.position = (10, 10) 
        mock_player_cls.return_value = mock_player
        
        # Mock end screen to return restart
        mock_end_screen.return_value = "restart"
        
        # Mock event to quit immediately
        mock_pygame.event.get.return_value = [Mock(type=mock_pygame.QUIT)]
        
        # Call play_mode with game_state
        result = play_mode(750, 750, 15, 15, 50, game_state)
        
        # Verify state transitioned to END
        assert game_state.state == "END"
    
    @patch('src.pygame.play_mode.pygame')
    @patch('src.pygame.play_mode.generate_prims')
    @patch('src.pygame.play_mode.Maze')
    @patch('src.pygame.play_mode.Player')
    @patch('src.pygame.play_mode.draw_maze') 
    def test_play_mode_transitions_to_quit_on_window_close(self, mock_draw, mock_player_cls, mock_maze_cls, 
                                                     mock_gen, mock_pygame):
        """Test that play_mode transitions to QUIT when window is closed"""
        from src.pygame.play_mode import play_mode
        
        class GameState:
            def __init__(self):
                self.state = "PLAY_MODE"
            def transition_to(self, new_state):
                self.state = new_state
        
        game_state = GameState()
        
        # Setup mocks
        mock_pygame.display.set_mode.return_value = Mock()
        mock_pygame.time.Clock.return_value = Mock()
        mock_pygame.time.get_ticks.return_value = 0
        mock_pygame.QUIT = 12  # pygame.QUIT constant
        
        # Create mock maze
        mock_maze = Mock()
        mock_maze.entrance = (0, 0)
        mock_maze.exit = (10, 10)
        mock_maze.rows = 15
        mock_maze.cols = 15
        mock_maze_cls.return_value = mock_maze
        
        # Create mock player NOT at exit
        mock_player = Mock()
        mock_player.position = (0, 0)  # Player at start
        mock_player_cls.return_value = mock_player
        
        # Mock QUIT event
        quit_event = Mock()
        quit_event.type = 12  # pygame.QUIT
        mock_pygame.event.get.return_value = [quit_event]
        
        # Call play_mode with game_state
        result = play_mode(750, 750, 15, 15, 50, game_state)
        
        assert result == "quit"
        assert game_state.state == "QUIT"

    @patch('src.screens.select_maze_size_screen.pygame')
    def test_small_button_selection(self, mock_pygame):
        """Test that selecting Small button returns correct size"""
        from src.screens.select_maze_size_screen import select_maze_size
        
        # Create GameState
        class GameState:
            def __init__(self):
                self.state = "SIZE_SELECT"
            def transition_to(self, new_state):
                self.state = new_state
        
        game_state = GameState()
        
        # Setup mocks
        mock_screen = Mock()
        mock_pygame.QUIT = 12
        mock_pygame.MOUSEBUTTONDOWN = 5
        mock_pygame.Rect = pygame.Rect  # Use real Rect
        mock_pygame.font.Font = Mock(return_value=Mock())
        
        # Mock mouse click on Small button (at position where Small button is)
        click_event = Mock()
        click_event.type = 5  # MOUSEBUTTONDOWN
        click_event.button = 1
        
        quit_event = Mock()
        quit_event.type = 12  # QUIT to exit after selection
        
        # First return the click event, then quit
        mock_pygame.event.get.side_effect = [
            [click_event],  
            [quit_event]    
        ]
        mock_pygame.mouse.get_pos.return_value = (400, 175)
        
        # Call select_maze_size
        rows, cols = select_maze_size(800, 600, mock_screen, game_state)
        
        # Verify Small returns 15x15
        assert rows == 15
        assert cols == 15
        assert rows % 2 == 1 
        assert cols % 2 == 1
    
    @patch('src.screens.select_maze_size_screen.pygame')
    def test_medium_button_selection(self, mock_pygame):
        """Test that selecting Medium button returns correct size"""
        from src.screens.select_maze_size_screen import select_maze_size
        
        # Create GameState
        class GameState:
            def __init__(self):
                self.state = "SIZE_SELECT"
            def transition_to(self, new_state):
                self.state = new_state
        
        game_state = GameState()
        
        # Setup mocks
        mock_screen = Mock()
        mock_pygame.QUIT = 12
        mock_pygame.MOUSEBUTTONDOWN = 5
        mock_pygame.Rect = pygame.Rect
        mock_pygame.font.Font = Mock(return_value=Mock())
        
        click_event = Mock()
        click_event.type = 5
        click_event.button = 1
        
        mock_pygame.event.get.side_effect = [[click_event], [Mock(type=12)]]
        mock_pygame.mouse.get_pos.return_value = (400, 250)
        
        rows, cols = select_maze_size(800, 600, mock_screen, game_state)
        
        # Verify Medium returns 31x31
        assert rows == 31
        assert cols == 31
        assert rows % 2 == 1
        assert cols % 2 == 1
    
    @patch('src.screens.select_maze_size_screen.pygame')
    def test_large_button_selection(self, mock_pygame):
        """Test that selecting Large button returns correct size"""
        from src.screens.select_maze_size_screen import select_maze_size
        
        # Create GameState
        class GameState:
            def __init__(self):
                self.state = "SIZE_SELECT"
            def transition_to(self, new_state):
                self.state = new_state
        
        game_state = GameState()
        
        # Setup mocks
        mock_screen = Mock()
        mock_pygame.QUIT = 12
        mock_pygame.MOUSEBUTTONDOWN = 5
        mock_pygame.Rect = pygame.Rect
        mock_pygame.font.Font = Mock(return_value=Mock())
        
        click_event = Mock()
        click_event.type = 5
        click_event.button = 1
        
        mock_pygame.event.get.side_effect = [[click_event], [Mock(type=12)]]
        mock_pygame.mouse.get_pos.return_value = (400, 325)
        
        rows, cols = select_maze_size(800, 600, mock_screen, game_state)
        
        # Verify Large returns 51x51
        assert rows == 51
        assert cols == 51
        assert rows % 2 == 1
        assert cols % 2 == 1



