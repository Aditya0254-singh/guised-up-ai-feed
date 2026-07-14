<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Builder;
use Illuminate\Database\Eloquent\Factories\HasFactory;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Relations\BelongsTo;

/**
 * App\Models\Interaction
 *
 * @property int $id
 * @property int $user_id
 * @property int $post_id
 * @property string $interaction_type
 * @property \Illuminate\Support\Carbon $created_at
 * @property \Illuminate\Support\Carbon $updated_at
 *
 * @property-read User $user
 * @property-read Post $post
 */
class Interaction extends Model
{
    use HasFactory;

    /**
     * Interaction type constants.
     *
     * Defined here so the allowed values have a single source of truth
     * across controllers, requests, and services, instead of hardcoded
     * strings scattered through the application.
     */
    public const TYPE_VIEW = 'VIEW';
    public const TYPE_REACTION = 'REACTION';
    public const TYPE_REPLY = 'REPLY';

    /**
     * All interaction types currently supported, matching the database
     * CHECK constraint on the interactions table.
     *
     * @var list<string>
     */
    public const TYPES = [
        self::TYPE_VIEW,
        self::TYPE_REACTION,
        self::TYPE_REPLY,
    ];

    /**
     * The attributes that are mass assignable.
     *
     * @var list<string>
     */
    protected $fillable = [
        'user_id',
        'post_id',
        'interaction_type',
    ];

    /**
     * Get the attributes that should be cast.
     *
     * @return array<string, string>
     */
    protected function casts(): array
    {
        return [
            'created_at' => 'datetime',
            'updated_at' => 'datetime',
        ];
    }

    /**
     * Get the user who performed this interaction.
     *
     * @return BelongsTo<User, Interaction>
     */
    public function user(): BelongsTo
    {
        return $this->belongsTo(User::class);
    }

    /**
     * Get the post this interaction was performed on.
     *
     * @return BelongsTo<Post, Interaction>
     */
    public function post(): BelongsTo
    {
        return $this->belongsTo(Post::class);
    }

    /**
     * Scope a query to only interactions of a given type.
     *
     * @param  Builder<Interaction>  $query
     * @return Builder<Interaction>
     */
    public function scopeOfType(Builder $query, string $type): Builder
    {
        return $query->where('interaction_type', $type);
    }

    /**
     * Scope a query to only interactions for a given post.
     *
     * @param  Builder<Interaction>  $query
     * @return Builder<Interaction>
     */
    public function scopeForPost(Builder $query, int $postId): Builder
    {
        return $query->where('post_id', $postId);
    }
}