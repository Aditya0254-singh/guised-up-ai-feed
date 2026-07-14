<?php

namespace Database\Factories;

use App\Models\User;
use Illuminate\Database\Eloquent\Factories\Factory;

/**
 * @extends Factory<\App\Models\Post>
 */
class PostFactory extends Factory
{
    /**
     * Realistic, first-person social post snippets rather than lorem ipsum.
     *
     * These are meant to be semantically meaningful, since they'll later be
     * fed through the AI service's sentence-transformer embedding pipeline
     * — nonsense text would produce meaningless embeddings and undermine
     * any future feed-ranking/search testing.
     *
     * @var list<string>
     */
    private const SAMPLE_POSTS = [
        'I finally finished my first marathon today.',
        'Spent the evening reading Atomic Habits.',
        'Cooking with my mom today was fun.',
        'Started learning the guitar again after years away.',
        'Rainy days like this make me want to just stay in and write.',
        'My tomato plants are finally starting to fruit!',
        'Took the long way home just to watch the sunset.',
        'Tried a new ramen place downtown, absolutely worth the wait.',
        'Three years sober today. Grateful for every small win.',
        'My dog learned a new trick and I could not stop laughing.',
        'Finally organized my bookshelf by color, small joys.',
        'Went for a 6am swim and it set the whole day right.',
        'Caught up with an old college friend over coffee.',
        'Repainted my bedroom this weekend, feels like a whole new space.',
        'Just submitted my thesis after months of late nights.',
    ];

    /**
     * Define the model's default state.
     *
     * @return array<string, mixed>
     */
    public function definition(): array
    {
        return [
            'user_id' => User::factory(),
            'content' => fake()->randomElement(self::SAMPLE_POSTS),
            'image_url' => fake()->boolean(30)
                ? 'https://picsum.photos/seed/' . fake()->uuid() . '/600/400'
                : null,
        ];
    }
}