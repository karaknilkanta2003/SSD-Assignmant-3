"""
Main Analysis Runner - Executes all analysis steps and generates results
"""
import os
import sys
import json
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

# Import custom modules
from preprocessing import CodePreprocessor
from summarization import ProjectSummarizer
from similarity_textual import TextualSimilarity
from similarity_structural import StructuralSimilarity
from similarity_semantic import SemanticSimilarity

# Set visualization style
sns.set_style('whitegrid')
plt.rcParams['figure.figsize'] = (12, 8)

def main():
    print("="*70)
    print(" CODE SIMILARITY ANALYSIS - VIDYAVICHAR PROJECT")
    print("="*70)
    print()
    
    # Define directories
    base_dir = Path(__file__).parent
    PROJECTS_DIR = base_dir / 'projects'
    RESULTS_DIR = base_dir / 'results'
    RESULTS_DIR.mkdir(exist_ok=True)
    
    # Get all project folders
    project_folders = [f for f in PROJECTS_DIR.iterdir() if f.is_dir() and not f.name.startswith('.')]
    project_folders.sort()
    
    print(f"Found {len(project_folders)} projects to analyze")
    print()
    
    # PART A: PREPROCESSING & DATA UNDERSTANDING
    print("="*70)
    print(" PART A: PREPROCESSING & DATA UNDERSTANDING")
    print("="*70)
    print()
    
    # Initialize components
    preprocessor = CodePreprocessor()
    summarizer = ProjectSummarizer()
    
    # Step 1: Preprocess all projects
    print("Step 1: Preprocessing projects...")
    preprocessed_data = {}
    
    for i, project_folder in enumerate(project_folders, 1):
        project_name = project_folder.name
        print(f"  [{i}/{len(project_folders)}] Processing {project_name}...")
        
        try:
            result = preprocessor.preprocess_project(project_folder)
            preprocessed_data[project_name] = result
            print(f"      [OK] Processed {result['total_files']} files, {result['total_loc']} LOC")
        except Exception as e:
            print(f"      [ERROR] {str(e)}")
    
    print(f"\n[SUCCESS] Preprocessed {len(preprocessed_data)} projects")
    print()
    
    # Step 2: Generate summaries
    print("Step 2: Generating project summaries...")
    summaries = []
    
    for i, project_folder in enumerate(project_folders, 1):
        project_name = project_folder.name
        if project_name not in preprocessed_data:
            continue
            
        print(f"  [{i}/{len(project_folders)}] Summarizing {project_name}...")
        
        try:
            summary = summarizer.summarize_project(project_folder)
            summary['project_name'] = project_name
            summaries.append(summary)
        except Exception as e:
            print(f"      ✗ Error: {str(e)}")
    
    # Create DataFrame
    summary_df = pd.DataFrame(summaries)
    cols = ['project_name'] + [col for col in summary_df.columns if col != 'project_name']
    summary_df = summary_df[cols]
    
    # Save summaries
    summary_df.to_csv(RESULTS_DIR / 'preprocessing_summary.csv', index=False)
    summary_df.to_json(RESULTS_DIR / 'preprocessing_summary.json', orient='records', indent=2)
    
    print(f"\n[SUCCESS] Generated summaries for {len(summaries)} projects")
    print(f"  Saved: preprocessing_summary.csv, preprocessing_summary.json")
    print()
    
    # Display summary statistics
    print("Summary Statistics:")
    print(f"  Average LOC: {summary_df['total_loc'].mean():.0f}")
    print(f"  Average Files: {summary_df['total_files'].mean():.0f}")
    print(f"  Average React Components: {summary_df['react_components'].mean():.0f}")
    print(f"  Average Express Routes: {summary_df['express_routes'].mean():.0f}")
    print(f"  Average Mongoose Models: {summary_df['mongoose_models'].mean():.0f}")
    print()
    
    # PART B: CODE SIMILARITY COMPUTATION
    print("="*70)
    print(" PART B: CODE SIMILARITY COMPUTATION")
    print("="*70)
    print()
    
    # Level 1: Textual Similarity
    print("Level 1: Computing Textual Similarity...")
    textual_analyzer = TextualSimilarity()
    textual_results = textual_analyzer.compute_pairwise_similarity(
        project_folders,
        preprocessed_data
    )
    textual_matrix = textual_analyzer.create_similarity_matrix(textual_results)
    textual_matrix.to_csv(RESULTS_DIR / 'textual_similarity_matrix.csv')
    print(f"[SUCCESS] Textual similarity complete. Saved: textual_similarity_matrix.csv")
    print()
    
    # Level 2: Structural Similarity
    print("Level 2: Computing Structural Similarity...")
    structural_analyzer = StructuralSimilarity()
    structural_results = structural_analyzer.compute_pairwise_similarity(
        project_folders,
        preprocessed_data
    )
    structural_matrix = structural_analyzer.create_similarity_matrix(structural_results)
    structural_matrix.to_csv(RESULTS_DIR / 'structural_similarity_matrix.csv')
    print(f"[SUCCESS] Structural similarity complete. Saved: structural_similarity_matrix.csv")
    print()
    
    # Level 3: Semantic Similarity
    print("Level 3: Computing Semantic Similarity...")
    print("  (This may take 10-20 minutes...)")
    semantic_analyzer = SemanticSimilarity()
    semantic_results = semantic_analyzer.compute_pairwise_similarity(
        project_folders,
        preprocessed_data
    )
    semantic_matrix = semantic_analyzer.create_similarity_matrix(semantic_results)
    semantic_matrix.to_csv(RESULTS_DIR / 'semantic_similarity_matrix.csv')
    print(f"[SUCCESS] Semantic similarity complete. Saved: semantic_similarity_matrix.csv")
    print()
    
    # Combined Similarity
    print("Computing Combined Similarity (weighted average)...")
    combined_matrix = (
        0.3 * textual_matrix +
        0.4 * structural_matrix +
        0.3 * semantic_matrix
    )
    combined_matrix.to_csv(RESULTS_DIR / 'combined_similarity_matrix.csv')
    print(f"[SUCCESS] Combined similarity complete. Saved: combined_similarity_matrix.csv")
    print()
    
    # Find most and least similar pairs
    print("Identifying most and least similar project pairs...")
    similarity_pairs = []
    n = len(combined_matrix)
    
    for i in range(n):
        for j in range(i+1, n):
            similarity_pairs.append({
                'Project 1': combined_matrix.index[i],
                'Project 2': combined_matrix.columns[j],
                'Combined Similarity': combined_matrix.iloc[i, j],
                'Textual': textual_matrix.iloc[i, j],
                'Structural': structural_matrix.iloc[i, j],
                'Semantic': semantic_matrix.iloc[i, j]
            })
    
    pairs_df = pd.DataFrame(similarity_pairs)
    pairs_df = pairs_df.sort_values('Combined Similarity', ascending=False)
    pairs_df.to_csv(RESULTS_DIR / 'similarity_pairs.csv', index=False)
    
    print("\nTop 5 Most Similar Pairs:")
    print(pairs_df.head(5).to_string(index=False))
    print("\nTop 5 Least Similar Pairs:")
    print(pairs_df.tail(5).to_string(index=False))
    print()
    
    # PART C: VISUALIZATION & REPORTING
    print("="*70)
    print(" PART C: VISUALIZATION & REPORTING")
    print("="*70)
    print()
    
    print("Generating visualizations...")
    
    # 1. Heatmaps
    print("  [1/5] Creating heatmaps...")
    fig, axes = plt.subplots(2, 2, figsize=(20, 18))
    
    sns.heatmap(textual_matrix, annot=False, cmap='YlOrRd', ax=axes[0, 0],
                cbar_kws={'label': 'Similarity Score'}, vmin=0, vmax=1)
    axes[0, 0].set_title('Textual Similarity Heatmap', fontsize=14, fontweight='bold')
    
    sns.heatmap(structural_matrix, annot=False, cmap='YlGnBu', ax=axes[0, 1],
                cbar_kws={'label': 'Similarity Score'}, vmin=0, vmax=1)
    axes[0, 1].set_title('Structural Similarity Heatmap', fontsize=14, fontweight='bold')
    
    sns.heatmap(semantic_matrix, annot=False, cmap='PuRd', ax=axes[1, 0],
                cbar_kws={'label': 'Similarity Score'}, vmin=0, vmax=1)
    axes[1, 0].set_title('Semantic Similarity Heatmap', fontsize=14, fontweight='bold')
    
    sns.heatmap(combined_matrix, annot=False, cmap='RdYlGn', ax=axes[1, 1],
                cbar_kws={'label': 'Similarity Score'}, vmin=0, vmax=1)
    axes[1, 1].set_title('Combined Similarity Heatmap', fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(RESULTS_DIR / 'similarity_heatmaps.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("      ✓ Saved: similarity_heatmaps.png")
    
    # 2. Network Graph
    print("  [2/5] Creating network graph...")
    try:
        import networkx as nx
        
        threshold = 0.6
        G = nx.Graph()
        
        for project in combined_matrix.index:
            G.add_node(project)
        
        for i in range(len(combined_matrix)):
            for j in range(i+1, len(combined_matrix)):
                similarity = combined_matrix.iloc[i, j]
                if similarity > threshold:
                    G.add_edge(
                        combined_matrix.index[i],
                        combined_matrix.columns[j],
                        weight=similarity
                    )
        
        plt.figure(figsize=(16, 12))
        pos = nx.spring_layout(G, k=2, iterations=50)
        
        nx.draw_networkx_nodes(G, pos, node_color='lightblue',
                             node_size=1000, alpha=0.9)
        
        edges = G.edges()
        weights = [G[u][v]['weight'] for u, v in edges]
        nx.draw_networkx_edges(G, pos, width=[w*3 for w in weights],
                             alpha=0.5, edge_color='gray')
        
        nx.draw_networkx_labels(G, pos, font_size=8, font_weight='bold')
        
        plt.title(f'Project Similarity Network (threshold > {threshold})',
                 fontsize=16, fontweight='bold')
        plt.axis('off')
        plt.tight_layout()
        plt.savefig(RESULTS_DIR / 'similarity_network.png', dpi=300, bbox_inches='tight')
        plt.close()
        print(f"      [OK] Saved: similarity_network.png")
    except Exception as e:
        print(f"      [ERROR] Error creating network graph: {e}")
    
    # 3. Average Similarity Bar Chart
    print("  [3/5] Creating bar charts...")
    avg_textual = textual_matrix.mean(axis=1)
    avg_structural = structural_matrix.mean(axis=1)
    avg_semantic = semantic_matrix.mean(axis=1)
    avg_combined = combined_matrix.mean(axis=1)
    
    avg_df = pd.DataFrame({
        'Project': combined_matrix.index,
        'Textual': avg_textual.values,
        'Structural': avg_structural.values,
        'Semantic': avg_semantic.values,
        'Combined': avg_combined.values
    })
    avg_df = avg_df.sort_values('Combined', ascending=False)
    avg_df.to_csv(RESULTS_DIR / 'average_similarity.csv', index=False)
    
    fig, ax = plt.subplots(figsize=(14, 10))
    x = np.arange(len(avg_df))
    width = 0.2
    
    ax.bar(x - 1.5*width, avg_df['Textual'], width, label='Textual', alpha=0.8)
    ax.bar(x - 0.5*width, avg_df['Structural'], width, label='Structural', alpha=0.8)
    ax.bar(x + 0.5*width, avg_df['Semantic'], width, label='Semantic', alpha=0.8)
    ax.bar(x + 1.5*width, avg_df['Combined'], width, label='Combined', alpha=0.8)
    
    ax.set_xlabel('Projects', fontsize=12)
    ax.set_ylabel('Average Similarity Score', fontsize=12)
    ax.set_title('Average Similarity by Metric per Project', fontsize=14, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(avg_df['Project'], rotation=45, ha='right')
    ax.legend()
    ax.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(RESULTS_DIR / 'average_similarity_bars.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("      [OK] Saved: average_similarity_bars.png")
    
    # 4. Distribution Plots
    print("  [4/5] Creating distribution plots...")
    def get_upper_triangle(matrix):
        return matrix.values[np.triu_indices_from(matrix.values, k=1)]
    
    textual_scores = get_upper_triangle(textual_matrix)
    structural_scores = get_upper_triangle(structural_matrix)
    semantic_scores = get_upper_triangle(semantic_matrix)
    combined_scores = get_upper_triangle(combined_matrix)
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    axes[0, 0].hist(textual_scores, bins=30, edgecolor='black', alpha=0.7, color='orange')
    axes[0, 0].set_title('Textual Similarity Distribution')
    axes[0, 0].set_xlabel('Similarity Score')
    axes[0, 0].set_ylabel('Frequency')
    
    axes[0, 1].hist(structural_scores, bins=30, edgecolor='black', alpha=0.7, color='blue')
    axes[0, 1].set_title('Structural Similarity Distribution')
    axes[0, 1].set_xlabel('Similarity Score')
    axes[0, 1].set_ylabel('Frequency')
    
    axes[1, 0].hist(semantic_scores, bins=30, edgecolor='black', alpha=0.7, color='purple')
    axes[1, 0].set_title('Semantic Similarity Distribution')
    axes[1, 0].set_xlabel('Similarity Score')
    axes[1, 0].set_ylabel('Frequency')
    
    axes[1, 1].hist(combined_scores, bins=30, edgecolor='black', alpha=0.7, color='green')
    axes[1, 1].set_title('Combined Similarity Distribution')
    axes[1, 1].set_xlabel('Similarity Score')
    axes[1, 1].set_ylabel('Frequency')
    
    plt.tight_layout()
    plt.savefig(RESULTS_DIR / 'similarity_distributions.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("      [OK] Saved: similarity_distributions.png")
    
    # 5. Statistical Summary
    print("  [5/5] Generating statistical summary...")
    metrics = {
        'Textual': textual_scores,
        'Structural': structural_scores,
        'Semantic': semantic_scores,
        'Combined': combined_scores
    }
    
    stats_data = []
    for name, scores in metrics.items():
        stats_data.append({
            'Metric': name,
            'Mean': np.mean(scores),
            'Median': np.median(scores),
            'Std Dev': np.std(scores),
            'Min': np.min(scores),
            'Max': np.max(scores),
            'Q1': np.percentile(scores, 25),
            'Q3': np.percentile(scores, 75)
        })
    
    stats_df = pd.DataFrame(stats_data)
    stats_df.to_csv(RESULTS_DIR / 'similarity_statistics.csv', index=False)
    print("      [OK] Saved: similarity_statistics.csv")
    
    print()
    print("="*70)
    print(" ANALYSIS COMPLETE!")
    print("="*70)
    print()
    print(f"Total Projects Analyzed: {len(project_folders)}")
    print(f"Total Pairwise Comparisons: {len(similarity_pairs)}")
    print()
    print("Results saved in results/ directory:")
    print("  - CSV files: Similarity matrices and statistics")
    print("  - PNG files: Visualizations and plots")
    print()
    print("Next steps:")
    print("  1. Review results in results/ folder")
    print("  2. Complete report using report_template.md")
    print("  3. Convert report to PDF for submission")
    print()
    print("="*70)

if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print(f"\n[ERROR] {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
