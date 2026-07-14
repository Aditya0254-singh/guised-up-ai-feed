<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;
// use Illuminate\Support\Facades\DB;

return new class extends Migration
{
    /**
     * Run the migrations.
     */
    public function up(): void
    {
        // TODO: Enable pgvector in production.
        // DB::statement('CREATE EXTENSION IF NOT EXISTS vector');

        Schema::create('embeddings', function (Blueprint $table) {
            $table->id();

            $table->foreignId('post_id')
                ->unique()
                ->constrained('posts')
                ->cascadeOnDelete();

            $table->string('model_name');

            // Temporary storage for embeddings.
            // Replace with vector(384) once pgvector is installed.
            $table->json('vector')->nullable();

            $table->timestamps();
        });

        // TODO: Replace JSON column with:
        // ALTER TABLE embeddings ADD COLUMN vector vector(384) NOT NULL;

        // TODO: Create IVFFlat index after pgvector installation.
        // DB::statement(
        //     'CREATE INDEX embeddings_vector_cosine_idx
        //      ON embeddings
        //      USING ivfflat (vector vector_cosine_ops)
        //      WITH (lists = 100)'
        // );
    }

    /**
     * Reverse the migrations.
     */
    public function down(): void
    {
        Schema::dropIfExists('embeddings');
    }
};