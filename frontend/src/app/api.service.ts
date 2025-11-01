import { HttpClient } from '@angular/common/http';
import { inject, Injectable } from '@angular/core';
import { Observable } from 'rxjs';

import { environment } from '../environments/environment';

export interface Item {
  id: number;
  name: string;
  description: string | null;
}

export interface CreateItemDto {
  name: string;
  description?: string | null;
}

@Injectable({ providedIn: 'root' })
export class ApiService {
  private readonly http = inject(HttpClient);

  fetchItems(): Observable<Item[]> {
    return this.http.get<Item[]>(`${environment.apiUrl}/items`);
  }

  createItem(payload: CreateItemDto): Observable<Item> {
    return this.http.post<Item>(`${environment.apiUrl}/items`, payload);
  }
}

