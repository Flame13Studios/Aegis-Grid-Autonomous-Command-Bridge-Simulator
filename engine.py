import time
import config
from database import SaveSystem
from visuals import BridgeRenderer
from enum import Enum, auto

class GameState(Enum):
    FLIGHT = auto(); COMBAT = auto(); MINING = auto()

class AegisEngine:
    def __init__(self):
        self.state = GameState.FLIGHT
        self.heat = 0.0
        self.hull = 100.0
        self.credits = config.STARTING_CREDITS
        self.metal = 0
        self.db = SaveSystem()
        self.renderer = BridgeRenderer()
        self.last_time = time.time()

    def get_radar_view(self):
        # Replace this with your actual ASCII grid generation logic
        return "🛸 Radar Active...\n[Grid Data Placeholder]"

    def update(self, key=None):
        dt = time.time() - self.last_time
        self.last_time = time.time()

        if key == 'c': self.state = GameState.COMBAT
        elif key == 'f': self.state = GameState.FLIGHT
        elif key == 'm': self.state = GameState.MINING

        # Simulation
        if self.state == GameState.COMBAT:
            self.heat = min(100.0, self.heat + (config.COMBAT_HEAT_GAIN * dt))
            self.hull = max(0.0, self.hull - (2.0 * dt))

        data = {
            "Credits": f"{self.credits:.1f}",
            "Hull": f"{self.hull:.1f}%",
            "Heat": f"{self.heat:.1f}%",
            "Metal": str(self.metal)
        }
        
        self.renderer.render(self.state, data, self.get_radar_view())