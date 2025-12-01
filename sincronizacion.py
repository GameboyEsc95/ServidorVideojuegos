# gamestate.py
import threading
from entities import Unit

class BattleState:
    """
    Recurso Compartido (Monitor).
    Contiene el estado de una batalla y protege el acceso con Mutex.
    """
    def __init__(self, battle_id):
        self.battle_id = battle_id
        self.units = []       # Lista compartida de unidades
        self.game_over = False
        
        # --- MECANISMO DE SINCRONIZACIÓN ---
        # Mutex (Lock) para proteger la lista 'units' de condiciones de carrera
        self.lock = threading.Lock() 

    def deploy_unit(self, unit_type, player_id):
        """
        Método seguro para hilos (Thread-safe) para añadir unidades.
        """
        # Adquirir el candado antes de modificar la lista
        with self.lock:
            new_id = len(self.units) + 1
            # Posición inicial depende del jugador (Arriba o Abajo)
            start_y = 0 if player_id == 1 else 100 
            new_unit = Unit(new_id, unit_type, x=50, y=start_y, hp=100)
            
            self.units.append(new_unit)
            # print(f"[Batalla {self.battle_id}] Jugador {player_id} desplegó {unit_type}")

    def update_physics(self):
        """
        Método seguro para calcular la física (movimiento/colisión).
        """
        with self.lock: # Sección Crítica
            for unit in self.units:
                if unit.alive:
                    # Lógica simple: avanzar hacia el centro
                    direction = 1 if unit.y < 50 else -1
                    unit.move(0, direction)

    def get_unit_count(self):
        """Lectura segura del estado."""
        with self.lock:
            return len(self.units)