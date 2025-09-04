class Superhero:
    def _init_(self, name, power_level, secret_identity):
        self._name = name.title()  # Public attribute
        self._power_level = power_level  # Protected attribute
        self.__secret_identity = secret_identity  # Private attribute

    def _str_(self):
        return f"Superhero: {self._name}, Power Level: {self._power_level}"

    # Method to use power
    def use_power(self):
        return f"{self._name} unleashes their power at level {self._power_level}!"

    # Getter for secret identity
    def get_secret_identity(self):
        return f"Secret identity: {self.__secret_identity}"

    # Setter for secret identity
    def set_secret_identity(self, new_identity):
        if isinstance(new_identity, str) and new_identity:
            self.__secret_identity = new_identity
            return f"Secret identity updated to {self.__secret_identity}."
        return "Invalid identity provided."

    # Boost power level
    def boost_power(self, increase):
        if increase > 0:
            self._power_level += increase
            return f"{self._name}'s power level increased to {self._power_level}."
        return "Increase must be positive."

    # Polymorphic method
    def special_ability(self):
        return f"{self._name} has no special ability defined."


class FlyingSuperhero(Superhero):
    def _init_(self, name, power_level, secret_identity, max_altitude):
        super()._init_(name, power_level, secret_identity)
        self._max_altitude = max_altitude

    # Override
    def special_ability(self):
        return f"{self._name} soars to {self._max_altitude} feet in the sky!"

    # Extra method
    def fly(self):
        return f"{self._name} is flying at an altitude of {self._max_altitude} feet!"


# Example usage
if __name__ == "_main_":
    hero1 = Superhero("wonder woman", 80, "Miss Watson")
    print(hero1)
    print(hero1.use_power())
    print(hero1.get_secret_identity())
    print(hero1.boost_power(10))
    print(hero1.special_ability())

    print("\n---\n")

    hero2 = FlyingSuperhero("Ultraman", 90, "Dushman", 30000)
    print(hero2)
    print(hero2.use_power())
    print(hero2.get_secret_identity())
    print(hero2.set_secret_identity("Bred Evans"))
    print(hero2.special_ability())
    print(hero2.fly())