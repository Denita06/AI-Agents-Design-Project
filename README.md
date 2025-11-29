# AI-Agents-Design-Project

A lightweight memory-augmented AI agent built with open-source models. This project demonstrates how structured memory, task planning, and tool integration can enhance an AI agent’s reasoning and performance.

## Overview
This project implements a **study helper AI agent** capable of reading PDF and DOCX files, processing their content, and generating structured outputs. The agent leverages memory-augmented design to recall past interactions and context, improving its ability to provide meaningful responses.

The project uses a **PEAS-based architecture**:

- **Performance measure**: Accuracy and helpfulness of the study outputs.  
- **Environment**: Local files (PDF/DOCX) provided by the user.  
- **Actuators**: Generates study output files or console outputs.  
- **Sensors**: Reads content from files.

## Features
- **File reading**: Supports `.pdf` and `.docx` file formats.  
- **Memory-augmented reasoning**: Maintains context and previous outputs for improved answers.  
- **Task planning**: Breaks down user requests into actionable steps.  
- **Tool integration**: Uses utility functions for saving output and processing file content.  
- **Lightweight and extensible**: Easy to extend with new tools, memory types, or file formats.

## Implementation Details
The project is implemented in **Python** with the following structure:


          ┌─────────────┐
          │ User Input  │
          │ (PDF/DOCX)  │
          └─────┬───────┘
                │
                ▼
        ┌───────────────┐
        │ File Reader   │
        │ (file_reader.py)
        └─────┬─────────┘
                │
                ▼
        ┌───────────────┐
        │ AI Agent      │
        │ (agent.py)    │
        │ Memory & Logic│
        └─────┬─────────┘
                │
                ▼
        ┌───────────────┐
        │ Output        │
        │ (utils.py /   │
        │ study_output.txt)
        └───────────────┘


