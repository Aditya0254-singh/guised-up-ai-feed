<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Builder;
use Illuminate\Database\Eloquent\Factories\HasFactory;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Relations\BelongsTo;
use Illuminate\Database\Eloquent\Relations\HasMany;
use Illuminate\Database\Eloquent\Relations\HasOne;

/**
 * App\Models\Post
 *
 * @property int $id
 * @property int $user_id
 * @property string $content
 * @property string|null $image_url
 * @property \Illuminate\Support\Carbon $created_at
 * @property \Illuminate\Support\Carbon $updated_at
 *
 * @property-read User $user
 * @property-read Embedding|null $embedding
 * @property-read \Illuminate\Database\Eloquent\Collection<int, Interaction> $interactions
 */
class Post extends Model
{
    use HasFactory;

    /**
     * The attributes that are mass assignable.
     *
     * @var list<string>
     */
    protected $fillable = [
        'user_id',
        'content',
        'image_url',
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
     * Get the user that authored this post.
     *
     * @return BelongsTo<User, Post>
     */
    public function user(): BelongsTo
    {
        return $this->belongsTo(User::class);
    }

    /**
     * Get the embedding generated for this post.
     *
     * @return HasOne<Embedding>
     */
    public function embedding(): HasOne
    {
        return $this->hasOne(Embedding::class);
    }

    /**
     * Get all interactions logged against this post.
     *
     * @return HasMany<Interaction>
     */
    public function interactions(): HasMany
    {
        return $this->hasMany(Interaction::class);
    }

    /**
     * Scope a query to eager load each post's embedding.
     *
     * Useful for feed/search flows that need to check embedding
     * existence or vector data without triggering N+1 queries.
     *
     * @param  Builder<Post>  $query
     * @return Builder<Post>
     */
    public function scopeWithEmbedding(Builder $query): Builder
    {
        return $query->with('embedding');
    }

    /**
     * Scope a query to only posts authored by a given user.
     *
     * @param  Builder<Post>  $query
     * @return Builder<Post>
     */
    public function scopeByUser(Builder $query, int $userId): Builder
    {
        return $query->where('user_id', $userId);
    }

    /**
     * Scope a query to order posts by most recent first.
     *
     * @param  Builder<Post>  $query
     * @return Builder<Post>
     */
    public function scopeLatestFirst(Builder $query): Builder
    {
        return $query->orderByDesc('created_at');
    }
}