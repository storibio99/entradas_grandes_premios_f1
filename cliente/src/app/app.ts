import { Component, inject, signal } from '@angular/core';
import { Router, RouterOutlet } from '@angular/router';

@Component({
  imports: [RouterOutlet],
  selector: 'app-root',
  styleUrl: './app.css',
  templateUrl: './app.html',
})
export class App {
  
  //navegar directamente al componente conciertos
  router:Router = inject(Router)

  ngOnInit(){
    this.router.navigate(["grandes-premios"])
  }

}
