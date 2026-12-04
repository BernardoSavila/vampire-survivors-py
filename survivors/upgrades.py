"""Melhorias disponíveis ao subir de nível. Cada uma é (nome, função que aplica).

Cada função recebe o `game` e mexe no que precisar (game.player, game.weapon, game.knives).
"""
import random


def _damage(game):
    game.weapon.damage *= 1.25


def _speed_fire(game):
    game.weapon.cooldown = max(0.15, game.weapon.cooldown * 0.85)


def _multishot(game):
    game.weapon.count += 1


def _hp(game):
    game.player.max_hp += 25
    game.player.hp = min(game.player.max_hp, game.player.hp + 40)


def _move(game):
    game.player.speed *= 1.1


def _magnet(game):
    game.player.pickup_radius *= 1.4


def _knife(game):
    game.knives.count += 1


def _knife_size(game):
    game.knives.knife_radius *= 1.25
    

def _shockwave(game):
    game.shockwave.active = True


def _shockwave_range(game):
    game.shockwave.radius *= 1.25


def _always(game):
    return True


def _has_knives(game):
    return game.knives.count > 0


def _no_shockwave(game):
    return not game.shockwave.active


def _has_shockwave(game):
    return game.shockwave.active


UPGRADES = [
    ("+25% dano", _damage, _always),
    ("+15% cadência de tiro", _speed_fire, _always),
    ("+1 projétil", _multishot, _always),
    ("+25 vida máx. (e cura)", _hp, _always),
    ("+10% velocidade", _move, _always),
    ("+40% alcance do íman", _magnet, _always),
    ("+1 faca orbital", _knife, _always),
    ("+25% tamanho das facas", _knife_size, _has_knives),
    ("Onda de choque (nova arma)", _shockwave, _no_shockwave),
    ("+25% alcance da onda de choque", _shockwave_range, _has_shockwave)
]

def random_choices(game, n=3):
    available = [(name, apply) for name, apply, condition in UPGRADES if condition(game)]
    return random.sample(available, min(n, len(available)))




    
    
