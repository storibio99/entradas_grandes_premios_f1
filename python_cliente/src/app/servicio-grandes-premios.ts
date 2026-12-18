import { inject, Service } from '@angular/core';
import { Observable } from 'rxjs';
import { Gran_premio } from './model/gran_premio';
import { HttpClient } from '@angular/common/http';
import { Reserva } from './model/reserva';

@Service()
export class ServicioGrandesPremios {


    servidor_pythonanywhere:string = "/"
    servidor_local:string = "/server/"

    // segun donde estemos habra que asignar
    //la ruta del servidor correspondiente
    servidor:string = this.servidor_pythonanywhere
    http:HttpClient = inject(HttpClient) //lo mismo que pedirlo en el constructor


    obtenerGrandesPremios():Observable<Gran_premio[]>{
        return this.http.get<Gran_premio[]>(this.servidor + "rest/obtener-grandes-premios")
    }




    obtenerDetallesGranPremio(id:number):Observable<Gran_premio>{
        return this.http.get<Gran_premio>(this.servidor + "rest/obtener-detalles-gran-premio?id=" + id)
    }


    registrarReserva(reserva:Reserva, id_gran_premio:number):Observable<string>{
        return this.http.post<string>(
            this.servidor + "rest/registrar-reserva-gran-premio",
            {
                id_gran_premio:id_gran_premio,
                reserva: reserva
            }
        )
    }

}
