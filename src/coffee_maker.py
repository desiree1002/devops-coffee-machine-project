import logging

# set up logging
# save messages to a file, with the time and level on each line
logging.basicConfig(filename="coffee_maker.log", level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s",)


#create a logger for this file
logger = logging.getLogger(__name__)

class CoffeeMaker:
    def __init__(self, water:int = 500, beans:int = 100, milk:int = 200):
        # initialise coffee maker with the default resources levels in ml/grams
        self.water = water
        self.beans = beans
        self.milk = milk

    # add resources to coffee maker
    def add_resources(self, water:int = 0, beans:int = 0, milk:int = 0):
        # security check: don't trust the user input, make sure they are 0 or more
        if not isinstance(water, int) or water < 0:
            raise ValueError("Water must be a whole number greater than or equal to 0")
        if not isinstance(beans, int) or beans < 0:
            raise ValueError("Beans must be a whole number greater than or equal to 0")
        if not isinstance(milk, int) or milk < 0:
            raise ValueError("Milk must be a whole number greater than or equal to 0")

        self.water += water
        self.beans += beans
        self.milk += milk
    
        # brew an espresso and update resources
    def brew_espresso(self):
        if self.water >= 50 and self.beans >= 10:
            self.water -= 50
            self.beans -= 10
            logger.info(f"Espresso brewed. Water left: {self.water}ml, beans left: {self.beans}g")
        else:
            logger.warning(f"Not enough resources to brew espresso. Water: {self.water}ml, beans: {self.beans}g")

        # brew a latte and update resources
    def brew_latte(self):
        if self.water >= 200 and self.beans >= 20 and self.milk >= 150:
            self.water -= 200
            self.beans -= 20
            self.milk -= 150
            logger.info(f"Latte brewed. Water left: {self.water}ml, beans left: {self.beans}g, milk left: {self.milk}ml")
        else:
            logger.warning(f"Not enough resources to brew latte. Water: {self.water}ml, beans: {self.beans}g, milk: {self.milk}ml")
