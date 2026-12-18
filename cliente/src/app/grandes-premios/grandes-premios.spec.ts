import { ComponentFixture, TestBed } from '@angular/core/testing';
import { GrandesPremios } from './grandes-premios';

describe('GrandesPremios', () => {
  let component: GrandesPremios;
  let fixture: ComponentFixture<GrandesPremios>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [GrandesPremios],
    }).compileComponents();

    fixture = TestBed.createComponent(GrandesPremios);
    component = fixture.componentInstance;
    await fixture.whenStable();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
