from ecosim.world import World


def test_same_seed_starts_same_world():
    a, b = World(seed=123), World(seed=123)
    assert a.plants == b.plants
    assert [(x.x, x.y, x.energy) for x in a.animals] == [(x.x, x.y, x.energy) for x in b.animals]


def test_tick_advances_world():
    world = World(seed=3)
    before = world.tick_count
    world.tick()
    assert world.tick_count == before + 1
    assert all(0 <= a.x < world.width and 0 <= a.y < world.height for a in world.animals)
