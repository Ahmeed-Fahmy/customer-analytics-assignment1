#!/bin/bash

# Create results folder on the host
mkdir -p /app/pipeline/results

# Copy all output files into results/
cp data_raw.csv data_preprocessed.csv results/
cp insight1.txt insight2.txt insight3.txt results/
cp summary_plot.png cluster_counts.txt results/

echo "All outputs copied to results/"

# Get the container ID and stop/remove it
CONTAINER_ID=$(hostname)
echo "Stopping container $CONTAINER_ID"
kill 1