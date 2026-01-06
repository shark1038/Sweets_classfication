def seed_data(db, Sweet, Ingredient, RecipeStep):
    """Seed the database with sweet data"""
    
    # Check if data already exists
    if Sweet.query.count() > 0:
        print("Database already contains sweets. Skipping seed.")
        return
    
    # List of sweets with their details
    sweets_data = [
        {
            "name": "Agra Petha",
            "description": "A translucent soft candy made from ash gourd, popular in Agra, India.",
            "image_url": "/static/images/agra_petha.jpg",
            "video_url": "https://www.youtube.com/watch?v=lzk2lVZkG-8",
            "ingredients": [
                {"name": "Ash gourd (white pumpkin)", "quantity": "1 kg"},
                {"name": "Sugar", "quantity": "800 g"},
                {"name": "Lime water", "quantity": "1 bowl"},
                {"name": "Cardamom powder", "quantity": "1/2 tsp"},
                {"name": "Saffron strands", "quantity": "a few"}
            ],
            "recipe_steps": [
                {"step_number": 1, "instruction": "Peel and cut the ash gourd into cubes."},
                {"step_number": 2, "instruction": "Soak the cubes in lime water for 2 hours."},
                {"step_number": 3, "instruction": "Rinse thoroughly and boil the pieces till semi-soft."},
                {"step_number": 4, "instruction": "Prepare sugar syrup with 1-string consistency."},
                {"step_number": 5, "instruction": "Add cubes into the syrup and cook till translucent."},
                {"step_number": 6, "instruction": "Let them soak overnight before serving."}
            ]
        },
        {
            "name": "Badusha",
            "description": "A deep-fried sweet dough ball soaked in sugar syrup, popular in South India.",
            "image_url": "/static/images/badusha.jpg",
            "video_url": "https://www.youtube.com/watch?v=4J7evf3qZ1I",
            "ingredients": [
                {"name": "Maida (flour)", "quantity": "1 cup"},
                {"name": "Baking soda", "quantity": "a pinch"},
                {"name": "Ghee", "quantity": "2 tbsp"},
                {"name": "Sugar", "quantity": "1 cup"},
                {"name": "Water", "quantity": "1/2 cup"},
                {"name": "Oil", "quantity": "for frying"}
            ],
            "recipe_steps": [
                {"step_number": 1, "instruction": "Mix maida, baking soda, and ghee into a smooth dough."},
                {"step_number": 2, "instruction": "Roll into small balls and make a depression in the center."},
                {"step_number": 3, "instruction": "Deep fry the balls until golden brown."},
                {"step_number": 4, "instruction": "Prepare sugar syrup with water and sugar."},
                {"step_number": 5, "instruction": "Soak fried balls in syrup for 1 hour."},
                {"step_number": 6, "instruction": "Remove and let them cool before serving."}
            ]
        },
        {
            "name": "Ariselu",
            "description": "A traditional sweet from Andhra Pradesh made with rice flour and jaggery.",
            "image_url": "/static/images/ariselu.jpg",
            "video_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
            "ingredients": [
                {"name": "Rice flour", "quantity": "2 cups"},
                {"name": "Jaggery", "quantity": "1 cup"},
                {"name": "Cardamom powder", "quantity": "1/2 tsp"},
                {"name": "Sesame seeds", "quantity": "2 tbsp"},
                {"name": "Ghee", "quantity": "2 tbsp"},
                {"name": "Oil", "quantity": "for deep frying"}
            ],
            "recipe_steps": [
                {"step_number": 1, "instruction": "Melt jaggery with a little water and strain to remove impurities."},
                {"step_number": 2, "instruction": "Mix rice flour, cardamom powder, and sesame seeds."},
                {"step_number": 3, "instruction": "Add the jaggery syrup to the flour mixture and knead into a soft dough."},
                {"step_number": 4, "instruction": "Divide the dough into small balls and flatten them."},
                {"step_number": 5, "instruction": "Deep fry in oil on medium heat until golden brown."},
                {"step_number": 6, "instruction": "Drain excess oil and let cool before serving."},
                {"step_number": 7, "instruction": "Store in an airtight container to maintain freshness."}
            ]
        },
        {
            "name": "Boondi Laddu",
            "description": "Sweet, deep-fried balls made from chickpea flour soaked in sugar syrup.",
            "image_url": "/static/images/boondi_laddu.jpg",
            "video_url": "https://www.youtube.com/watch?v=ZbHwxYGejQ0",
            "ingredients": [
                {"name": "Chickpea flour", "quantity": "1 cup"},
                {"name": "Sugar", "quantity": "1 cup"},
                {"name": "Cardamom powder", "quantity": "1/4 tsp"},
                {"name": "Saffron strands", "quantity": "a pinch"},
                {"name": "Cashews and almonds", "quantity": "for garnish"},
                {"name": "Ghee", "quantity": "2 tbsp"}
            ],
            "recipe_steps": [
                {"step_number": 1, "instruction": "Prepare a smooth batter with chickpea flour and water."},
                {"step_number": 2, "instruction": "Pour the batter through a perforated ladle into hot oil to make small balls (boondi)."},
                {"step_number": 3, "instruction": "Fry until golden and drain excess oil."},
                {"step_number": 4, "instruction": "Prepare sugar syrup with saffron and cardamom."},
                {"step_number": 5, "instruction": "Soak the fried boondi in syrup for 10 minutes."},
                {"step_number": 6, "instruction": "Add chopped nuts and ghee, mix well."},
                {"step_number": 7, "instruction": "Shape into laddus while still warm."}
            ]
        },
        {
            "name": "Brown Kalakand",
            "description": "A rich, caramelized milk-based sweet with a distinctive brown color.",
            "image_url": "/static/images/brown_kalakand.jpg",
            "video_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
            "ingredients": [
                {"name": "Full cream milk", "quantity": "1 liter"},
                {"name": "Sugar", "quantity": "1 cup"},
                {"name": "Cardamom powder", "quantity": "1/4 tsp"},
                {"name": "Ghee", "quantity": "1 tbsp"},
                {"name": "Pistachios", "quantity": "for garnish"}
            ],
            "recipe_steps": [
                {"step_number": 1, "instruction": "Boil milk in a heavy-bottomed pan, stirring continuously."},
                {"step_number": 2, "instruction": "Reduce the milk to one-third of its original volume."},
                {"step_number": 3, "instruction": "Add sugar and continue cooking until it starts to caramelize."},
                {"step_number": 4, "instruction": "Add cardamom powder and ghee, mix well."},
                {"step_number": 5, "instruction": "Pour into a greased tray and let it cool."},
                {"step_number": 6, "instruction": "Garnish with pistachios and cut into squares."}
            ]
        },
        {
            "name": "Cham Cham Sweet",
            "description": "A Bengali sweet made from chenna (paneer) soaked in sugar syrup.",
            "image_url": "/static/images/cham_cham.jpg",
            "video_url": "https://www.youtube.com/watch?v=nJKn3kG95Xs",
            "ingredients": [
                {"name": "Milk", "quantity": "1 liter"},
                {"name": "Lemon juice", "quantity": "2 tbsp"},
                {"name": "Sugar", "quantity": "1 cup"},
                {"name": "Water", "quantity": "4 cups"},
                {"name": "Cardamom pods", "quantity": "2"},
                {"name": "Food color (optional)", "quantity": "a few drops"}
            ],
            "recipe_steps": [
                {"step_number": 1, "instruction": "Curdle the milk with lemon juice to make chenna."},
                {"step_number": 2, "instruction": "Knead the chenna into smooth dough and shape into oblong pieces."},
                {"step_number": 3, "instruction": "Boil water in a large pot and cook the chenna pieces for 10 minutes."},
                {"step_number": 4, "instruction": "Prepare sugar syrup with cardamom pods."},
                {"step_number": 5, "instruction": "Add the cooked chenna pieces to the syrup."},
                {"step_number": 6, "instruction": "Let them soak in syrup for at least 2 hours."},
                {"step_number": 7, "instruction": "Serve chilled, garnished with pistachios if desired."}
            ]
        },
        {
            "name": "Gulab Jamun",
            "description": "Deep-fried balls soaked in rose-flavored sugar syrup.",
            "image_url": "/static/images/gulab_jamun.jpg",
            "video_url": "https://www.youtube.com/watch?v=kpICuDNn4hY",
            "ingredients": [
                {"name": "Milk powder", "quantity": "1 cup"},
                {"name": "All-purpose flour", "quantity": "2 tbsp"},
                {"name": "Baking soda", "quantity": "1/2 tsp"},
                {"name": "Ghee", "quantity": "2 tbsp"},
                {"name": "Sugar", "quantity": "2 cups"},
                {"name": "Water", "quantity": "1 cup"},
                {"name": "Rose water", "quantity": "1 tsp"}
            ],
            "recipe_steps": [
                {"step_number": 1, "instruction": "Make a dough with milk powder, flour, baking soda, and ghee."},
                {"step_number": 2, "instruction": "Shape the dough into small balls."},
                {"step_number": 3, "instruction": "Fry the balls in oil until golden brown."},
                {"step_number": 4, "instruction": "Prepare sugar syrup with water, sugar, and rose water."},
                {"step_number": 5, "instruction": "Soak the fried balls in sugar syrup for at least 1 hour."},
                {"step_number": 6, "instruction": "Serve warm or at room temperature."}
            ]
        },
        {
            "name": "Jilebi",
            "description": "A sweet made from fermented batter, deep-fried and soaked in sugar syrup.",
            "image_url": "/static/images/jilebi.jpg",
            "video_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
            "ingredients": [
                {"name": "All-purpose flour", "quantity": "1 cup"},
                {"name": "Yogurt", "quantity": "2 tbsp"},
                {"name": "Water", "quantity": "as needed"},
                {"name": "Sugar", "quantity": "1 cup"},
                {"name": "Saffron strands", "quantity": "a few"},
                {"name": "Cardamom powder", "quantity": "1/4 tsp"}
            ],
            "recipe_steps": [
                {"step_number": 1, "instruction": "Mix flour and yogurt with water to make a smooth batter."},
                {"step_number": 2, "instruction": "Let the batter ferment for 8-10 hours."},
                {"step_number": 3, "instruction": "Prepare sugar syrup with saffron and cardamom."},
                {"step_number": 4, "instruction": "Fill the batter in a cloth with a small hole or a squeeze bottle."},
                {"step_number": 5, "instruction": "Squeeze the batter into hot oil in circular motions."},
                {"step_number": 6, "instruction": "Fry until golden and crisp, then soak in sugar syrup."},
                {"step_number": 7, "instruction": "Serve hot or at room temperature."}
            ]
        },
        {
            "name": "Kaja",
            "description": "A deep-fried pastry soaked in sugar syrup.",
            "image_url": "/static/images/kaja.jpg",
            "video_url": "https://www.youtube.com/watch?v=l7kR2du4jW4",
            "ingredients": [
                {"name": "Maida (flour)", "quantity": "1 cup"},
                {"name": "Sugar", "quantity": "1 cup"},
                {"name": "Cardamom powder", "quantity": "1/4 tsp"},
                {"name": "Ghee", "quantity": "2 tbsp"},
                {"name": "Water", "quantity": "for making dough"}
            ],
            "recipe_steps": [
                {"step_number": 1, "instruction": "Make a dough with maida, ghee, and water."},
                {"step_number": 2, "instruction": "Roll it out, apply ghee, and fold multiple times to create layers."},
                {"step_number": 3, "instruction": "Cut into squares or diamonds."},
                {"step_number": 4, "instruction": "Deep fry in hot oil until golden brown."},
                {"step_number": 5, "instruction": "Prepare sugar syrup with cardamom powder."},
                {"step_number": 6, "instruction": "Soak the fried pieces in syrup for 15 minutes."},
                {"step_number": 7, "instruction": "Remove and let them cool before serving."}
            ]
        },
        {
            "name": "Kaju Katli",
            "description": "Cashew fudge cut into diamond shapes.",
            "image_url": "/static/images/kaju_katli.jpg",
            "video_url": "https://www.youtube.com/watch?v=XaAl3t1O8ss",
            "ingredients": [
                {"name": "Cashew nuts", "quantity": "1 cup"},
                {"name": "Sugar", "quantity": "1/2 cup"},
                {"name": "Water", "quantity": "1/4 cup"},
                {"name": "Cardamom powder", "quantity": "1/4 tsp"},
                {"name": "Ghee", "quantity": "1 tbsp"},
                {"name": "Silver leaf (vark)", "quantity": "optional"}
            ],
            "recipe_steps": [
                {"step_number": 1, "instruction": "Grind cashew nuts into a fine powder."},
                {"step_number": 2, "instruction": "Prepare sugar syrup with water."},
                {"step_number": 3, "instruction": "Add cashew powder to the syrup and mix well."},
                {"step_number": 4, "instruction": "Cook until it forms a dough-like consistency."},
                {"step_number": 5, "instruction": "Add cardamom powder and ghee, mix well."},
                {"step_number": 6, "instruction": "Roll out the mixture, apply silver leaf if desired."},
                {"step_number": 7, "instruction": "Cut into diamond shapes when cool."}
            ]
        },
        {
            "name": "Kova Puri",
            "description": "A deep-fried pastry stuffed with sweetened khoya and dry fruits.",
            "image_url": "/static/images/kova_puri.jpg",
            "video_url": "https://www.youtube.com/watch?v=O-1pQ4yHhOY",
            "ingredients": [
                {"name": "Khoya", "quantity": "1 cup"},
                {"name": "Sugar", "quantity": "1/2 cup"},
                {"name": "All-purpose flour", "quantity": "1 cup"},
                {"name": "Ghee", "quantity": "2 tbsp"},
                {"name": "Cashews and raisins", "quantity": "for stuffing"},
                {"name": "Cardamom powder", "quantity": "1/4 tsp"}
            ],
            "recipe_steps": [
                {"step_number": 1, "instruction": "Mix khoya, sugar, and cardamom powder for the filling."},
                {"step_number": 2, "instruction": "Add chopped cashews and raisins to the filling."},
                {"step_number": 3, "instruction": "Prepare a dough with flour and ghee."},
                {"step_number": 4, "instruction": "Roll out small discs of dough and place filling in the center."},
                {"step_number": 5, "instruction": "Fold and seal the edges to form a puri."},
                {"step_number": 6, "instruction": "Deep fry until golden brown."},
                {"step_number": 7, "instruction": "Serve hot or at room temperature."}
            ]
        },
        {
            "name": "Milk Badam Barfi",
            "description": "A milk-based sweet with almonds, garnished with silver leaf.",
            "image_url": "/static/images/milk_badam_barfi.jpg",
            "video_url": "https://www.youtube.com/watch?v=2m7hvZHrBWI",
            "ingredients": [
                {"name": "Milk", "quantity": "1 liter"},
                {"name": "Sugar", "quantity": "1/2 cup"},
                {"name": "Almonds", "quantity": "1/4 cup"},
                {"name": "Cardamom powder", "quantity": "1/4 tsp"},
                {"name": "Silver leaf", "quantity": "for garnish"},
                {"name": "Ghee", "quantity": "1 tbsp"}
            ],
            "recipe_steps": [
                {"step_number": 1, "instruction": "Soak almonds, peel and grind them into a paste."},
                {"step_number": 2, "instruction": "Boil milk and reduce it to a thick consistency."},
                {"step_number": 3, "instruction": "Add sugar and cardamom powder, cook until it thickens further."},
                {"step_number": 4, "instruction": "Add almond paste and ghee, mix well."},
                {"step_number": 5, "instruction": "Pour into a greased tray and let it cool."},
                {"step_number": 6, "instruction": "Garnish with silver leaf and cut into squares."}
            ]
        },
        {
            "name": "Milk Mysore Pak",
            "description": "A ghee-laden sweet made from gram flour, milk, and sugar.",
            "image_url": "/static/images/milk_mysore_pak.jpg",
            "video_url": "https://www.youtube.com/watch?v=V3k2PZz4lrI",
            "ingredients": [
                {"name": "Gram flour", "quantity": "1 cup"},
                {"name": "Sugar", "quantity": "1 cup"},
                {"name": "Milk", "quantity": "1/2 cup"},
                {"name": "Ghee", "quantity": "1/2 cup"},
                {"name": "Cardamom powder", "quantity": "1/4 tsp"}
            ],
            "recipe_steps": [
                {"step_number": 1, "instruction": "Roast gram flour in ghee until golden brown."},
                {"step_number": 2, "instruction": "Mix sugar and milk in another pan, bring to a boil."},
                {"step_number": 3, "instruction": "Add the roasted gram flour to the milk mixture."},
                {"step_number": 4, "instruction": "Add cardamom powder and remaining ghee."},
                {"step_number": 5, "instruction": "Cook until the mixture thickens and leaves the sides of the pan."},
                {"step_number": 6, "instruction": "Pour into a greased tray and cut into pieces when semi-set."},
                {"step_number": 7, "instruction": "Let it cool completely before serving."}
            ]
        },
        {
            "name": "Milk Peda",
            "description": "A milk-based sweet with condensed milk and sugar, shaped into small balls.",
            "image_url": "/static/images/milk_peda.jpg",
            "video_url": "https://www.youtube.com/watch?v=AlxglKqF2GA",
            "ingredients": [
                {"name": "Milk", "quantity": "1 liter"},
                {"name": "Sugar", "quantity": "1/2 cup"},
                {"name": "Condensed milk", "quantity": "1/2 cup"},
                {"name": "Cardamom powder", "quantity": "1/4 tsp"},
                {"name": "Pistachios", "quantity": "for garnish"}
            ],
            "recipe_steps": [
                {"step_number": 1, "instruction": "Boil the milk until it reduces to half."},
                {"step_number": 2, "instruction": "Add condensed milk and continue cooking."},
                {"step_number": 3, "instruction": "Add sugar and cardamom powder, mix well."},
                {"step_number": 4, "instruction": "Cook until the mixture thickens and leaves the sides of the pan."},
                {"step_number": 5, "instruction": "Let it cool slightly, then shape into small pedas."},
                {"step_number": 6, "instruction": "Garnish with pistachios and let them cool completely."}
            ]
        },
        {
            "name": "Mothichoor Laddu",
            "description": "A sweet made from finely ground gram flour and sugar, shaped into small round balls.",
            "image_url": "/static/images/mothichoor_laddu.jpg",
            "video_url": "https://www.youtube.com/watch?v=PaRa2tA5aTo",
            "ingredients": [
                {"name": "Gram flour", "quantity": "1 cup"},
                {"name": "Sugar", "quantity": "1/2 cup"},
                {"name": "Ghee", "quantity": "1/4 cup"},
                {"name": "Cardamom powder", "quantity": "1/4 tsp"},
                {"name": "Saffron", "quantity": "a few strands"},
                {"name": "Melon seeds", "quantity": "1 tbsp"}
            ],
            "recipe_steps": [
                {"step_number": 1, "instruction": "Make a thin batter with gram flour and water."},
                {"step_number": 2, "instruction": "Pour the batter through a perforated ladle to make tiny boondis."},
                {"step_number": 3, "instruction": "Fry until golden and drain excess oil."},
                {"step_number": 4, "instruction": "Prepare sugar syrup with saffron and cardamom."},
                {"step_number": 5, "instruction": "Add the fried boondis to the syrup and mix well."},
                {"step_number": 6, "instruction": "Add melon seeds and ghee, shape into laddus while still warm."},
                {"step_number": 7, "instruction": "Let them cool before serving."}
            ]
        },
        {
            "name": "Mysore Pak",
            "description": "A rich, ghee-laden sweet made from gram flour, sugar, and ghee.",
            "image_url": "/static/images/mysore_pak.jpg",
            "video_url": "https://www.youtube.com/watch?v=V3k2PZz4lrI",
            "ingredients": [
                {"name": "Gram flour", "quantity": "1 cup"},
                {"name": "Sugar", "quantity": "1 cup"},
                {"name": "Ghee", "quantity": "1/2 cup"},
                {"name": "Water", "quantity": "1/4 cup"},
                {"name": "Cardamom powder", "quantity": "1/4 tsp"}
            ],
            "recipe_steps": [
                {"step_number": 1, "instruction": "Roast gram flour in ghee until golden brown."},
                {"step_number": 2, "instruction": "In a separate pan, prepare sugar syrup with water and sugar."},
                {"step_number": 3, "instruction": "Slowly pour the syrup into the roasted gram flour, stirring continuously."},
                {"step_number": 4, "instruction": "Add cardamom powder and remaining ghee."},
                {"step_number": 5, "instruction": "Cook until the mixture solidifies and leaves the sides of the pan."},
                {"step_number": 6, "instruction": "Pour into a greased tray and cut into pieces when semi-set."},
                {"step_number": 7, "instruction": "Let it cool completely before serving."}
            ]
        },
        {
            "name": "Rasmalai",
            "description": "Soft cheese patties soaked in sweetened, thickened milk flavored with cardamom.",
            "image_url": "/static/images/rasmalai.jpg",
            "video_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
            "ingredients": [
                {"name": "Milk", "quantity": "2 liters"},
                {"name": "Lemon juice", "quantity": "2 tbsp"},
                {"name": "Sugar", "quantity": "1 cup"},
                {"name": "Cardamom pods", "quantity": "4-5"},
                {"name": "Saffron strands", "quantity": "a few"},
                {"name": "Pistachios and almonds", "quantity": "for garnish"}
            ],
            "recipe_steps": [
                {"step_number": 1, "instruction": "Curdle 1 liter of milk with lemon juice to make chenna."},
                {"step_number": 2, "instruction": "Knead the chenna and shape into flat discs."},
                {"step_number": 3, "instruction": "Cook the discs in sugar syrup for 10 minutes."},
                {"step_number": 4, "instruction": "Boil the remaining milk until it reduces to half."},
                {"step_number": 5, "instruction": "Add sugar, cardamom, and saffron to the reduced milk."},
                {"step_number": 6, "instruction": "Squeeze the cooked chenna discs and add to the flavored milk."},
                {"step_number": 7, "instruction": "Chill for a few hours, garnish with nuts before serving."}
            ]
        },
        {
            "name": "Rava Laddu",
            "description": "A sweet made from semolina, sugar, and ghee, shaped into balls.",
            "image_url": "/static/images/rava_laddu.jpg",
            "video_url": "https://www.youtube.com/watch?v=cXnxCOj8fEw",
            "ingredients": [
                {"name": "Semolina (rava)", "quantity": "1 cup"},
                {"name": "Sugar", "quantity": "3/4 cup"},
                {"name": "Ghee", "quantity": "1/2 cup"},
                {"name": "Cashews", "quantity": "10-12"},
                {"name": "Raisins", "quantity": "10-12"},
                {"name": "Cardamom powder", "quantity": "1/2 tsp"}
            ],
            "recipe_steps": [
                {"step_number": 1, "instruction": "Roast semolina in ghee until it turns golden brown."},
                {"step_number": 2, "instruction": "Roast cashews and raisins separately and keep aside."},
                {"step_number": 3, "instruction": "Add sugar and cardamom powder to the roasted semolina."},
                {"step_number": 4, "instruction": "Add enough warm water to make a thick mixture."},
                {"step_number": 5, "instruction": "Add the roasted cashews and raisins, mix well."},
                {"step_number": 6, "instruction": "Shape into small laddus while the mixture is still warm."},
                {"step_number": 7, "instruction": "Let them cool before serving."}
            ]
        },
        {
            "name": "Sununda",
            "description": "A traditional sweet made from rice flour and jaggery, often served during festivals.",
            "image_url": "/static/images/sununda.jpg",
            "video_url": "https://www.youtube.com/watch?v=nnpZr4OKbuI",
            "ingredients": [
                {"name": "Rice flour", "quantity": "1 cup"},
                {"name": "Jaggery", "quantity": "3/4 cup"},
                {"name": "Ghee", "quantity": "2 tbsp"},
                {"name": "Cardamom powder", "quantity": "1/4 tsp"},
                {"name": "Coconut", "quantity": "1/4 cup, grated"}
            ],
            "recipe_steps": [
                {"step_number": 1, "instruction": "Heat ghee in a pan and add rice flour, cooking it until fragrant."},
                {"step_number": 2, "instruction": "Dissolve jaggery in a little water and strain to remove impurities."},
                {"step_number": 3, "instruction": "Add the jaggery syrup to the flour mixture."},
                {"step_number": 4, "instruction": "Add cardamom powder and grated coconut, mix well."},
                {"step_number": 5, "instruction": "Cook until the mixture thickens."},
                {"step_number": 6, "instruction": "Shape the mixture into small balls and serve."}
            ]
        },
        {
            "name": "White Kalakand",
            "description": "A soft, milk-based sweet with a white color and mild flavor.",
            "image_url": "/static/images/white_kalakand.jpg",
            "video_url": "https://www.youtube.com/watch?v=sWQd_aC3ghI",
            "ingredients": [
                {"name": "Full cream milk", "quantity": "1 liter"},
                {"name": "Sugar", "quantity": "1 cup"},
                {"name": "Cardamom powder", "quantity": "1/4 tsp"},
                {"name": "Lemon juice", "quantity": "1 tbsp"},
                {"name": "Pistachios", "quantity": "for garnish"}
            ],
            "recipe_steps": [
                {"step_number": 1, "instruction": "Boil milk and reduce it to half."},
                {"step_number": 2, "instruction": "Add sugar and cardamom powder, cook until it thickens."},
                {"step_number": 3, "instruction": "Add lemon juice and cook until it starts to leave the sides of the pan."},
                {"step_number": 4, "instruction": "Pour into a greased tray and let it cool."},
                {"step_number": 5, "instruction": "Garnish with chopped pistachios."},
                {"step_number": 6, "instruction": "Cut into pieces when completely cooled."}
            ]
        }
    ]
    
    # Add sweets to database
    for sweet_data in sweets_data:
        # Create sweet
        sweet = Sweet(
            name=sweet_data["name"],
            description=sweet_data["description"],
            image_url=sweet_data["image_url"],
            video_url=sweet_data["video_url"]
        )
        db.session.add(sweet)
        db.session.flush()  # Flush to get the sweet ID
        
        # Add ingredients
        for ing_data in sweet_data["ingredients"]:
            ingredient = Ingredient(
                name=ing_data["name"],
                quantity=ing_data["quantity"],
                sweet_id=sweet.id
            )
            db.session.add(ingredient)
        
        # Add recipe steps
        for step_data in sweet_data["recipe_steps"]:
            step = RecipeStep(
                step_number=step_data["step_number"],
                instruction=step_data["instruction"],
                sweet_id=sweet.id
            )
            db.session.add(step)
    
    # Commit all changes
    db.session.commit()
    print(f"Added {len(sweets_data)} sweets to the database")