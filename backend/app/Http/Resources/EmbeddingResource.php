<?php

namespace App\Http\Resources;

use Illuminate\Http\Request;
use Illuminate\Http\Resources\Json\JsonResource;

/**
 * @mixin \App\Models\Embedding
 *
 * Exists for completeness (e.g. debugging/admin tooling in a future phase)
 * but deliberately never serializes the raw vector — high-dimensional
 * float arrays have no useful purpose in a client-facing API response and
 * would bloat payloads for no benefit.
 */
class EmbeddingResource extends JsonResource
{
    /**
     * Transform the resource into an array.
     *
     * @return array<string, mixed>
     */
    public function toArray(Request $request): array
    {
        return [
            'model_name' => $this->model_name,
            'created_at' => $this->created_at,
        ];
    }
}