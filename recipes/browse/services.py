import recipes
from recipes.adapters.repository import AbstractRepository
from recipes.domainmodel.recipe import Recipe


def get_number_of_recipes(repo: AbstractRepository):
    # TODO: Task 2 Lab-08
    return repo.get_number_of_recipes()


def get_recipes(repo: AbstractRepository):
    # TODO: Task 2 Lab-08
    return repo.get_recipes(0, 10, 'ASC')
