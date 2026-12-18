import { Component, inject, signal } from '@angular/core';
import { Gran_premio } from '../model/gran_premio';
import { ServicioGrandesPremios } from '../servicio-grandes-premios';
import { Router } from '@angular/router';

@Component({
  imports: [],
  selector: 'app-grandes-premios',
  styleUrl: './grandes-premios.css',
  templateUrl: './grandes-premios.html',
})
export class GrandesPremios {
  
  grandesPremios = signal<Gran_premio[]>([])
  servicioGrandesPremios:ServicioGrandesPremios = inject(ServicioGrandesPremios)
  router:Router = inject(Router)

  ngOnInit():void{
    this.servicioGrandesPremios.obtenerGrandesPremios().subscribe( res => this.procesarRespuestaGrandesPremios(res) )
  }

  procesarRespuestaGrandesPremios(res:Gran_premio[]){
    //alert("Respuesta recibida, mira la consola")
    console.log(res)
    this.grandesPremios.set(res)
  }

  mostrarDetalles(gp:Gran_premio){
    //alert("mostrar detalles del gran premio de id: " + gp.id)

    //navegar al componente detalles y darle la id que queremos mostrar
    this.router.navigate(["detalles-gran-premio", gp.id])

    //this.servicioGrandesPremios.obtenerDetallesGranPremio(gp.id).subscribe( res => this.mostrarDetallesGranPremio(res) )
  }

  // hacerlo mejor en tetalles concierto
  // mostrarDetallesGranPremio(gp:Gran_premio){
  //   alert("mostrar detalles del gran premio: " + gp.circuito)
  // }

}
