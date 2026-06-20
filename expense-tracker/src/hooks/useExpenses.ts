'use client';

import { useState, useEffect } from 'react';
import { Expense } from '@/types';

export function useExpenses() {
  const [expenses, setExpenses] = useState<Expense[]>([]);
  const [isLoaded, setIsLoaded] = useState(false);

  const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

  useEffect(() => {
    async function loadExpenses() {
      try {
        const res = await fetch(`${API_URL}/api/expenses`);
        if (!res.ok) throw new Error('Failed to fetch expenses');
        const data = await res.json();
        setExpenses(data);
      } catch (error) {
        console.error('Error loading expenses:', error);
      } finally {
        setIsLoaded(true);
      }
    }
    loadExpenses();
  }, [API_URL]);

  const addExpense = async (expense: Omit<Expense, 'id'>) => {
    try {
      const res = await fetch(`${API_URL}/api/expenses`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(expense),
      });
      if (!res.ok) throw new Error('Failed to add expense');
      const newExpense = await res.json();
      setExpenses((prev) => [newExpense, ...prev]);
    } catch (error) {
      console.error('Error adding expense:', error);
    }
  };

  const updateExpense = async (updatedExpense: Expense) => {
    try {
      const { id, ...updateData } = updatedExpense;
      const res = await fetch(`${API_URL}/api/expenses/${id}`, {
        method: 'PUT',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(updateData),
      });
      if (!res.ok) throw new Error('Failed to update expense');
      const savedExpense = await res.json();
      setExpenses((prev) =>
        prev.map((exp) => (exp.id === id ? savedExpense : exp))
      );
    } catch (error) {
      console.error('Error updating expense:', error);
    }
  };

  const deleteExpense = async (id: string) => {
    try {
      const res = await fetch(`${API_URL}/api/expenses/${id}`, {
        method: 'DELETE',
      });
      if (!res.ok) throw new Error('Failed to delete expense');
      setExpenses((prev) => prev.filter((exp) => exp.id !== id));
    } catch (error) {
      console.error('Error deleting expense:', error);
    }
  };

  return {
    expenses,
    isLoaded,
    addExpense,
    updateExpense,
    deleteExpense,
  };
}

