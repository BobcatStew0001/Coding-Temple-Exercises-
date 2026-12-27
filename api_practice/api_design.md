Recipe Manager 

Resources: 
	Recipe
	Categories
	Ingredients
	
Relationships: 
	Recipes to Ingredients(many-to-many)
		Recipes need many ingredients and the same ingredient can be used in several recipes. 
	Categories to Recipes(one-to-many) 
		Categories can include many recipes but a recipe can't be in multiple categories.
Endpoints:

		POST:
		/recipes
			Adds a new recipe to the Recipe Manager
		/categories 
			Adds a new category to the Recipe Manager
		GET:
		/categories
			Returns a list of all categories
		/recipes
			Returns a list of all recipes
		/recipes/{recipe_id}
			Return a specific recipe from the Recipe Manager
		/categories/{title}
			Return a specific category by title. 
		PATCH:
			/categories/{category_id}
				Edits a category in the list of all categories
			/recipes/{recipe_id}
				Edits a recipe by recipe_id
		DELETE:
			/categories/{category_id}
				Deletes the category by the id from the Recipe Manager
			/recipes/{recipe_id}
				Deletes the recipe by the id from the Recipe Manager

Schema:
	Request:

		POST /recipes{
				title, 
				ingredients, 
				instructions, 
				category_id
			}
	Response:

		POST /recipes{
			recipe_id,
			title,
			category_id
			}
	Request:

		POST /categories{
				title, 
				description:optional, 
			}
	Response:

		POST /categories{
				id,
				title, 
				description
			}

	Request: 
		GET /recipes/{id}{
			"id":"integer"
		}
	Response:
		GET /recipes/{id}{
			"id": "integer",
			"title": "String"
			"ingredients": "String", 
			"category_id": "integer"
		}
	Request:
		GET /categories/{title}{
			"title": "string(required, 200)"
		}
	Response:
		GET /categories/{title}{
			"id": "integer", 
			"title": "string", 
			"description": "string"
		}
Authentication
	- Anyone can view recipes and categories without logging in.

	- Logged-in users can create recipes and categories.

	- Users can edit or delete only the recipes they created. The server stores which user created each recipe to check this.

	- Only admins can edit or delete categories.

Error responses: GET /recipes/{recipes_id}
- `200 OK`: The recipe was found and returned.

- `404 Not Found`: No recipe exists with that ID.

- `422 Unprocessable Content`: The ID isn't a valid integer.

- `500 Internal Server Error`: Something unexpected went wrong on the server.

