import { Component } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { CommonModule } from '@angular/common';
import { HttpClientModule, HttpClient } from '@angular/common/http';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [CommonModule, FormsModule, HttpClientModule],
  templateUrl: './app.html',
  styleUrls: ['./app.css']
})
export class AppComponent {
  name = '';
  age: number | null = null;
  users: any[] = [];

  constructor(private http: HttpClient) {}

  postData() {
    const url = 'http://127.0.0.1:8000/user';
    const payload = { name: this.name, age: this.age };
    this.http.post(url, payload).subscribe({
      next: (res) => {
        alert('User submitted!');
        this.name = '';
        this.age = null;
      },
      error: (err) => {
        alert('POST failed: ' + JSON.stringify(err));
      },
    });
  }

  fetchData() {
    const url = 'http://127.0.0.1:8000/user';
    this.http.get<any[]>(url).subscribe({
      next: (data) => {
        this.users = data;
      },
      error: (err) => {
        alert('GET failed: ' + JSON.stringify(err));
        console.error(err);
      },
    });
  }
}
