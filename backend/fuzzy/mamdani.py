"""
fuzzy/mamdani.py
================
Sistema de inferência fuzzy Mamdani (Mamdani-Assilian, 1975).
 
Fluxo:
  1. Fuzzificação  — mapeia entradas crisp → graus de pertinência
  2. Avaliação de regras — AND/OR sobre antecedentes
  3. Implicação — corte (min) ou produto das consequentes
  4. Agregação — união (max) de todas as consequentes ativadas
  5. Defuzzificação — converte conjunto agregado em valor crisp
 """