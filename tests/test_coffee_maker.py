import pytest
from src.coffee_maker import CoffeeMaker

#tests the constructor
def test_default_resources():
    machine = CoffeeMaker()

    assert machine.water == 500
    assert machine.beans == 100
    assert machine.milk == 200

# test adding resources to the coffee maker
def test_add_resources():
    machine = CoffeeMaker()

    # add 150ml of water, 50g of beans, and 100ml of milk to the coffee maker
    machine.add_resources(150, 50, 100)

    # test that the resources have been updated correctly
    assert machine.water == 650
    assert machine.beans == 150 
    assert machine.milk == 300

# test successful brewing espresso
def test_brew_espresso():
    machine = CoffeeMaker()

    machine.brew_espresso()

    #check if resources have been updated correctly
    assert machine.water == 450
    assert machine.beans == 90
    assert machine.milk == 200

# test successful brewing latte
def test_brew_latte():
    machine = CoffeeMaker()

    machine.brew_latte()

    #check if resources have been updated correctly
    assert machine.water == 300
    assert machine.beans == 80
    assert machine.milk == 50

# security test: bad input should be rejected and not change the resources
def test_add_resources_bad_input():
    machine = CoffeeMaker()

    # a negative amount would drain the resources, so it should be rejected
    with pytest.raises(ValueError):
        machine.add_resources(water=-500)
    
    # text instead of a number should be rejected
    with pytest.raises(ValueError):
        machine.add_resources(beans="100")
    
    # resources should be exactly the same as before
    assert machine.water == 500
    assert machine.beans == 100
    assert machine.milk == 200

# test brewing espresso when there isnt enough water
def test_brew_espresso_not_enough_water():
    #start with only 30ml of water, which is not enough to brew an espresso
    machine = CoffeeMaker(water=30)

    machine.brew_espresso()

    # resources should be exactly the same as before
    assert machine.water == 30
    assert machine.beans == 100
    assert machine.milk == 200

# logging test: a failed brew should log a warning
def test_brew_espresso_not_enough_water_logs_warning(caplog):
    machine = CoffeeMaker(water=30)

    machine.brew_espresso()

    # caplog collects everything that was logged during the test
    assert "Not enough resources to brew espresso" in caplog.text