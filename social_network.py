class Person:
    '''
    A class representing a person in a social network.
    Attributes:
        name (str): The name of the person.
        friends (list): A list of friends (Person objects).
    Methods:
        add_friend(friend): Adds a friend to the person's friend list.
   '''
    
    def __init__(self, name: str):
        """
        Initialize a Person with a name and an empty friends list.
        """
        if not isinstance(name, str):
            raise TypeError("name must be a string")
        self.name = name
        self.friends = []

    def add_friend(self, friend):
        """
        Add a Person instance to this person's friends list.
        Does nothing if friend is already present or if friend is self.
        """
        if not isinstance(friend, Person):
            raise TypeError("friend must be a Person instance")
        if friend is self:
            # Do not add self as friend
            return
        if friend in self.friends:
            return
        self.friends.append(friend)


class SocialNetwork:
    '''
    A class representing a social network.
    Attributes:
        people (dict): A dictionary mapping names to Person objects.
    Methods:
        add_person(name): Adds a new person to the network.
        add_friendship(person1_name, person2_name): Creates a friendship between two people.
        print_network(): Prints the names of all people and their friends.
    '''
    
    def __init__(self):
        """
        Initialize the social network with an empty people dict.
        Keys are person names (str), values are Person instances.
        """
        self.people = {}

    def add_person(self, name: str):
        """
        Add a new person to the network. If the person already exists,
        this is a no-op.
        """
        if not isinstance(name, str):
            raise TypeError("name must be a string")
        if name in self.people:
            # Prevent duplicate users
            print(f"Person '{name}' already exists in the network.")
            return
        self.people[name] = Person(name)

    def add_friendship(self, person1_name: str, person2_name: str):
        """
        Create a bidirectional friendship between two existing people.
        If either person does not exist, prints an error and does nothing.
        """
        missing = [n for n in (person1_name, person2_name) if n not in self.people]
        if missing:
            if len(missing) == 1:
                print(f"Error: {missing[0]} doesn't exist")
            else:
                print(f"Error: {', '.join(missing)} don't exist")
            return

        p1 = self.people[person1_name]
        p2 = self.people[person2_name]

        # Add each other as friends (Person.add_friend avoids duplicates)
        p1.add_friend(p2)
        p2.add_friend(p1)

    def print_network(self):
        """
        Print all people and their friends. Each line contains the person's name
        followed by a colon and a comma-separated list of friend names.
        """
        for name in sorted(self.people.keys()):
            person = self.people[name]
            if person.friends:
                friend_names = ", ".join(friend.name for friend in person.friends)
                print(f"{person.name}: {friend_names}")
            else:
                print(f"{person.name}:")



if __name__ == "__main__":
    # Demo / simple tests
    network = SocialNetwork()

    # Add people
    network.add_person("Alex")
    network.add_person("Jordan")
    network.add_person("Morgan")

    # Attempt duplicate add
    network.add_person("Alex")  # should print a message and be a no-op

    # Create friendships
    network.add_friendship("Alex", "Jordan")
    network.add_friendship("Alex", "Morgan")
    network.add_friendship("Jordan", "Taylor")  # Error: Taylor doesn't exist

    # Print the network
    network.print_network()

    # Quick assertions (not raising when wrong to keep demo simple)
    # Verify Alex has Jordan and Morgan
    alex = network.people.get("Alex")
    if alex:
        assert any(f.name == "Jordan" for f in alex.friends)
        assert any(f.name == "Morgan" for f in alex.friends)

# A: Graphs support the right algorithms, are mapped more naturally, and are more explicit about relationships between entities.
# B: Lists or trees wouldn't work as well because they don't naturally represent bidirectional relationships and connections between multiple entities.
# C: When adding friends, we must ensure both persons exist in the network to avoid errors. Along with that, trade-offs include handling duplicate friendships and self-friendships appropriately.