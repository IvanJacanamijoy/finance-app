import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class ApiService {
  private apiUrl = 'http://localhost:8001'; // Update this with your backend URL

  constructor(private http: HttpClient) { }

  // Example method to get all categories
  getCategories(): Observable<any> {
    return this.http.get(`${this.apiUrl}/categorias`);
  }

  // Example method to create a new transaction
  createTransaction(transaction: any): Observable<any> {
    return this.http.post(`${this.apiUrl}/transacciones`, transaction);
  }

  // Add more methods here for other endpoints as needed
}
